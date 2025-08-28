#!/usr/bin/env python3
"""
Simple tests for CRUD operations in the Known Issue Database
No external dependencies required
"""

import sys
import os
from datetime import datetime
from unittest.mock import Mock

# Add the app directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'app'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.models import Issue, Category, Priority, Status
from app.schemas import IssueCreate, IssueUpdate, IssueSearch
from app import crud

def run_test(test_name, test_func):
    """Helper function to run a test and report results"""
    try:
        test_func()
        print(f"✅ {test_name} - PASSED")
        return True
    except Exception as e:
        print(f"❌ {test_name} - FAILED: {e}")
        return False

def test_create_issue():
    """Test issue creation"""
    # Arrange
    mock_db = Mock()
    issue_data = {
        "title": "Test Issue",
        "description": "Test description",
        "category": Category.BUG,
        "priority": Priority.MEDIUM,
        "status": Status.OPEN,
        "tags": "test",
        "resolution": None
    }
    issue_create = IssueCreate(**issue_data)
    
    # Mock database operations
    mock_db.add.return_value = None
    mock_db.commit.return_value = None
    mock_db.refresh.return_value = None
    
    # Act
    result = crud.create_issue(mock_db, issue_create)
    
    # Assert
    assert result is not None
    assert result.title == "Test Issue"
    assert result.category == Category.BUG
    mock_db.add.assert_called_once()
    mock_db.commit.assert_called_once()

def test_get_issue():
    """Test issue retrieval"""
    # Arrange
    mock_db = Mock()
    sample_issue = Issue(
        id=1,
        title="Test Issue",
        description="Test description",
        category=Category.BUG,
        priority=Priority.MEDIUM,
        status=Status.OPEN,
        tags="test",
        resolution=None,
        created_date=datetime.now(),
        updated_date=None
    )
    
    # Mock database query
    mock_db.query.return_value.filter.return_value.first.return_value = sample_issue
    
    # Act
    result = crud.get_issue(mock_db, 1)
    
    # Assert
    assert result is not None
    assert result.id == 1
    assert result.title == "Test Issue"

def test_get_issue_not_found():
    """Test issue retrieval when not found"""
    # Arrange
    mock_db = Mock()
    mock_db.query.return_value.filter.return_value.first.return_value = None
    
    # Act
    result = crud.get_issue(mock_db, 999)
    
    # Assert
    assert result is None

def test_get_issues():
    """Test multiple issues retrieval"""
    # Arrange
    mock_db = Mock()
    sample_issues = [
        Issue(id=1, title="Issue 1", description="Desc 1", category=Category.BUG, 
              priority=Priority.MEDIUM, status=Status.OPEN, tags="test", resolution=None,
              created_date=datetime.now(), updated_date=None),
        Issue(id=2, title="Issue 2", description="Desc 2", category=Category.FEATURE,
              priority=Priority.HIGH, status=Status.OPEN, tags="test", resolution=None,
              created_date=datetime.now(), updated_date=None)
    ]
    
    # Mock database query
    mock_db.query.return_value.offset.return_value.limit.return_value.all.return_value = sample_issues
    
    # Act
    result = crud.get_issues(mock_db, skip=0, limit=10)
    
    # Assert
    assert len(result) == 2
    assert result[0].title == "Issue 1"
    assert result[1].title == "Issue 2"

def test_search_issues_basic():
    """Test basic search functionality"""
    # Arrange
    mock_db = Mock()
    search_params = IssueSearch(query="test", page=1, limit=10)
    
    # Mock database query chain
    mock_query = Mock()
    mock_db.query.return_value = mock_query
    mock_query.filter.return_value = mock_query
    mock_query.count.return_value = 1
    mock_query.offset.return_value = mock_query
    mock_query.limit.return_value = mock_query
    mock_query.all.return_value = []
    
    # Act
    result = crud.search_issues(mock_db, search_params)
    
    # Assert
    assert result.total == 1
    assert result.page == 1
    assert result.limit == 10

def test_search_issues_with_filters():
    """Test search with category filter"""
    # Arrange
    mock_db = Mock()
    search_params = IssueSearch(category="Bug", page=1, limit=10)
    
    # Mock database query chain
    mock_query = Mock()
    mock_db.query.return_value = mock_query
    mock_query.filter.return_value = mock_query
    mock_query.count.return_value = 2
    mock_query.offset.return_value = mock_query
    mock_query.limit.return_value = mock_query
    mock_query.all.return_value = []
    
    # Act
    result = crud.search_issues(mock_db, search_params)
    
    # Assert
    assert result.total == 2
    assert result.pages == 1

def test_search_issues_pagination():
    """Test search pagination"""
    # Arrange
    mock_db = Mock()
    search_params = IssueSearch(page=2, limit=5)
    
    # Mock database query chain
    mock_query = Mock()
    mock_db.query.return_value = mock_query
    mock_query.filter.return_value = mock_query
    mock_query.count.return_value = 15
    mock_query.offset.return_value = mock_query
    mock_query.limit.return_value = mock_query
    mock_query.all.return_value = []
    
    # Act
    result = crud.search_issues(mock_db, search_params)
    
    # Assert
    assert result.total == 15
    assert result.page == 2
    assert result.limit == 5
    assert result.pages == 3  # 15 items / 5 per page = 3 pages

def test_update_issue():
    """Test issue update"""
    # Arrange
    mock_db = Mock()
    update_data = IssueUpdate(title="Updated Title", priority=Priority.HIGH)
    
    # Create a sample issue to update
    sample_issue = Issue(
        id=1,
        title="Original Title",
        description="Original description",
        category=Category.BUG,
        priority=Priority.MEDIUM,
        status=Status.OPEN,
        tags="test",
        resolution=None,
        created_date=datetime.now(),
        updated_date=None
    )
    
    # Mock database operations
    mock_db.query.return_value.filter.return_value.first.return_value = sample_issue
    mock_db.commit.return_value = None
    mock_db.refresh.return_value = None
    
    # Act
    result = crud.update_issue(mock_db, 1, update_data)
    
    # Assert
    assert result is not None
    assert result.title == "Updated Title"
    assert result.priority == Priority.HIGH
    mock_db.commit.assert_called_once()

def test_update_issue_not_found():
    """Test issue update when not found"""
    # Arrange
    mock_db = Mock()
    update_data = IssueUpdate(title="Updated Title")
    mock_db.query.return_value.filter.return_value.first.return_value = None
    
    # Act
    result = crud.update_issue(mock_db, 999, update_data)
    
    # Assert
    assert result is None

def test_delete_issue():
    """Test issue deletion"""
    # Arrange
    mock_db = Mock()
    sample_issue = Issue(
        id=1,
        title="Test Issue",
        description="Test description",
        category=Category.BUG,
        priority=Priority.MEDIUM,
        status=Status.OPEN,
        tags="test",
        resolution=None,
        created_date=datetime.now(),
        updated_date=None
    )
    
    # Mock database operations
    mock_db.query.return_value.filter.return_value.first.return_value = sample_issue
    mock_db.delete.return_value = None
    mock_db.commit.return_value = None
    
    # Act
    result = crud.delete_issue(mock_db, 1)
    
    # Assert
    assert result is True
    mock_db.delete.assert_called_once_with(sample_issue)
    mock_db.commit.assert_called_once()

def test_delete_issue_not_found():
    """Test issue deletion when not found"""
    # Arrange
    mock_db = Mock()
    mock_db.query.return_value.filter.return_value.first.return_value = None
    
    # Act
    result = crud.delete_issue(mock_db, 999)
    
    # Assert
    assert result is False

def test_get_issue_stats():
    """Test issue statistics"""
    # Arrange
    mock_db = Mock()
    
    # Mock database queries
    mock_db.query.return_value.count.return_value = 10
    mock_db.query.return_value.filter.return_value.count.return_value = 5
    
    # Act
    result = crud.get_issue_stats(mock_db)
    
    # Assert
    assert result["total"] == 10
    assert result["open"] == 5
    assert result["resolved"] == 5
    assert "by_priority" in result
    assert "by_category" in result

def test_search_issues_edge_cases():
    """Test search with edge case values"""
    # Arrange
    mock_db = Mock()
    search_params = IssueSearch(query="", page=1, limit=10)  # Empty query
    
    # Mock database query chain
    mock_query = Mock()
    mock_db.query.return_value = mock_query
    mock_query.filter.return_value = mock_query
    mock_query.count.return_value = 0
    mock_query.offset.return_value = mock_query
    mock_query.limit.return_value = mock_query
    mock_query.all.return_value = []
    
    # Act
    result = crud.search_issues(mock_db, search_params)
    
    # Assert
    assert result.total == 0
    # Empty query should still work but return no results

def main():
    """Run all tests"""
    print("🧪 Running CRUD Tests...\n")
    
    tests = [
        ("Create Issue", test_create_issue),
        ("Get Issue", test_get_issue),
        ("Get Issue Not Found", test_get_issue_not_found),
        ("Get Issues", test_get_issues),
        ("Search Issues Basic", test_search_issues_basic),
        ("Search Issues with Filters", test_search_issues_with_filters),
        ("Search Issues Pagination", test_search_issues_pagination),
        ("Update Issue", test_update_issue),
        ("Update Issue Not Found", test_update_issue_not_found),
        ("Delete Issue", test_delete_issue),
        ("Delete Issue Not Found", test_delete_issue_not_found),
        ("Get Issue Stats", test_get_issue_stats),
        ("Search Issues Edge Cases", test_search_issues_edge_cases),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        if run_test(test_name, test_func):
            passed += 1
        print()  # Empty line for readability
    
    print(f"🎯 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! CRUD operations are working correctly.")
    else:
        print("⚠️  Some tests failed. Please check the implementation.")
    
    return passed == total

if __name__ == "__main__":
    main()
