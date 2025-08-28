#!/usr/bin/env python3
"""
Integration tests for CRUD operations with actual database
"""

import sys
import os
import tempfile
import shutil
from datetime import datetime

# Add the app directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'app'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.database import SessionLocal, create_tables, get_db
from app.models import Issue, Category, Priority, Status
from app.schemas import IssueCreate, IssueUpdate, IssueSearch
from app import crud

def run_integration_test(test_name, test_func):
    """Helper function to run an integration test and report results"""
    try:
        test_func()
        print(f"✅ {test_name} - PASSED")
        return True
    except Exception as e:
        print(f"❌ {test_name} - FAILED: {e}")
        return False

def test_database_creation():
    """Test that database tables can be created"""
    # This test verifies the database schema is correct
    create_tables()
    print("✅ Database tables created successfully")

def test_issue_lifecycle():
    """Test complete issue lifecycle: create, read, update, delete"""
    # Create a test database session
    db = SessionLocal()
    
    try:
        # Test 1: Create issue
        issue_data = {
            "title": "Integration Test Issue",
            "description": "This is a test issue for integration testing",
            "category": Category.BUG,
            "priority": Priority.HIGH,
            "status": Status.OPEN,
            "tags": "integration-test, crud",
            "resolution": None
        }
        
        issue_create = IssueCreate(**issue_data)
        created_issue = crud.create_issue(db, issue_create)
        
        assert created_issue is not None
        assert created_issue.title == "Integration Test Issue"
        assert created_issue.id is not None
        
        # Test 2: Read issue
        retrieved_issue = crud.get_issue(db, created_issue.id)
        assert retrieved_issue is not None
        assert retrieved_issue.title == "Integration Test Issue"
        assert retrieved_issue.category == Category.BUG
        
        # Test 3: Update issue
        update_data = IssueUpdate(
            title="Updated Integration Test Issue",
            status=Status.IN_PROGRESS,
            resolution="Working on a fix"
        )
        
        updated_issue = crud.update_issue(db, created_issue.id, update_data)
        assert updated_issue is not None
        assert updated_issue.title == "Updated Integration Test Issue"
        assert updated_issue.status == Status.IN_PROGRESS
        assert updated_issue.resolution == "Working on a fix"
        
        # Test 4: Search issues
        search_params = IssueSearch(
            query="Integration Test",
            category="Bug",
            page=1,
            limit=10
        )
        
        search_result = crud.search_issues(db, search_params)
        assert search_result.total >= 1
        assert len(search_result.issues) >= 1
        
        # Test 5: Delete issue
        delete_result = crud.delete_issue(db, created_issue.id)
        assert delete_result is True
        
        # Verify deletion
        deleted_issue = crud.get_issue(db, created_issue.id)
        assert deleted_issue is None
        
    finally:
        db.close()

def test_search_functionality():
    """Test search functionality with actual data"""
    db = SessionLocal()
    
    try:
        # Create a few test issues
        test_issues = [
            {
                "title": "Search Test Issue 1",
                "description": "This is a bug related to search functionality",
                "category": Category.BUG,
                "priority": Priority.MEDIUM,
                "status": Status.OPEN,
                "tags": "search, bug, test",
                "resolution": None
            },
            {
                "title": "Search Test Issue 2",
                "description": "This is a feature request for advanced search",
                "category": Category.FEATURE,
                "priority": Priority.LOW,
                "status": Status.OPEN,
                "tags": "search, feature, enhancement",
                "resolution": None
            },
            {
                "title": "Search Test Issue 3",
                "description": "This is a performance issue with search",
                "category": Category.PERFORMANCE,
                "priority": Priority.HIGH,
                "status": Status.IN_PROGRESS,
                "tags": "search, performance, optimization",
                "resolution": "Investigating the root cause"
            }
        ]
        
        created_issues = []
        for issue_data in test_issues:
            issue_create = IssueCreate(**issue_data)
            created_issue = crud.create_issue(db, issue_create)
            created_issues.append(created_issue)
        
        # Test search by query
        search_params = IssueSearch(query="search", page=1, limit=10)
        search_result = crud.search_issues(db, search_params)
        assert search_result.total >= 3
        
        # Test search by category
        search_params = IssueSearch(category="Bug", page=1, limit=10)
        search_result = crud.search_issues(db, search_params)
        assert search_result.total >= 1
        
        # Test search by priority
        search_params = IssueSearch(priority="High", page=1, limit=10)
        search_result = crud.search_issues(db, search_params)
        assert search_result.total >= 1
        
        # Test search by status
        search_params = IssueSearch(status="Open", page=1, limit=10)
        search_result = crud.search_issues(db, search_params)
        assert search_result.total >= 2
        
        # Test search by tags
        search_params = IssueSearch(tags="bug", page=1, limit=10)
        search_result = crud.search_issues(db, search_params)
        assert search_result.total >= 1
        
        # Test combined search
        search_params = IssueSearch(
            query="search",
            category="Bug",
            priority="Medium",
            page=1,
            limit=10
        )
        search_result = crud.search_issues(db, search_params)
        assert search_result.total >= 1
        
        # Clean up test issues
        for issue in created_issues:
            crud.delete_issue(db, issue.id)
            
    finally:
        db.close()

def test_statistics():
    """Test statistics functionality"""
    db = SessionLocal()
    
    try:
        # Get current stats
        stats = crud.get_issue_stats(db)
        
        # Verify stats structure
        assert "total" in stats
        assert "open" in stats
        assert "resolved" in stats
        assert "by_priority" in stats
        assert "by_category" in stats
        
        # Verify stats are non-negative
        assert stats["total"] >= 0
        assert stats["open"] >= 0
        assert stats["resolved"] >= 0
        
        # Verify priority and category counts are dictionaries
        assert isinstance(stats["by_priority"], dict)
        assert isinstance(stats["by_category"], dict)
        
    finally:
        db.close()

def test_pagination():
    """Test pagination functionality"""
    db = SessionLocal()
    
    try:
        # Create multiple test issues for pagination testing
        test_issues = []
        for i in range(15):
            issue_data = {
                "title": f"Pagination Test Issue {i+1}",
                "description": f"This is pagination test issue number {i+1}",
                "category": Category.BUG,
                "priority": Priority.MEDIUM,
                "status": Status.OPEN,
                "tags": f"pagination, test, {i+1}",
                "resolution": None
            }
            
            issue_create = IssueCreate(**issue_data)
            created_issue = crud.create_issue(db, issue_create)
            test_issues.append(created_issue)
        
        # Test first page
        search_params = IssueSearch(page=1, limit=5)
        search_result = crud.search_issues(db, search_params)
        assert search_result.total == 15
        assert search_result.page == 1
        assert search_result.limit == 5
        assert search_result.pages == 3  # 15 items / 5 per page = 3 pages
        assert len(search_result.issues) == 5
        
        # Test second page
        search_params = IssueSearch(page=2, limit=5)
        search_result = crud.search_issues(db, search_params)
        assert search_result.page == 2
        assert len(search_result.issues) == 5
        
        # Test third page
        search_params = IssueSearch(page=3, limit=5)
        search_result = crud.search_issues(db, search_params)
        assert search_result.page == 3
        assert len(search_result.issues) == 5
        
        # Test page with custom limit
        search_params = IssueSearch(page=1, limit=10)
        search_result = crud.search_issues(db, search_params)
        assert search_result.limit == 10
        assert search_result.pages == 2  # 15 items / 10 per page = 2 pages
        
        # Clean up test issues
        for issue in test_issues:
            crud.delete_issue(db, issue.id)
            
    finally:
        db.close()

def main():
    """Run all integration tests"""
    print("🧪 Running Integration Tests...\n")
    
    tests = [
        ("Database Creation", test_database_creation),
        ("Issue Lifecycle", test_issue_lifecycle),
        ("Search Functionality", test_search_functionality),
        ("Statistics", test_statistics),
        ("Pagination", test_pagination),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        if run_integration_test(test_name, test_func):
            passed += 1
        print()  # Empty line for readability
    
    print(f"🎯 Integration Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All integration tests passed! CRUD operations work correctly with the database.")
    else:
        print("⚠️  Some integration tests failed. Please check the database and implementation.")
    
    return passed == total

if __name__ == "__main__":
    main()
