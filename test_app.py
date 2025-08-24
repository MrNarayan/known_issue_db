#!/usr/bin/env python3
"""
Simple Test Script for Known Issue Database

This script tests the basic functionality of the application components.
"""

import sys
import os

# Add the app directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

def test_imports():
    """Test that all modules can be imported successfully"""
    print("🧪 Testing imports...")
    
    try:
        from app import models, schemas, crud, database
        print("✅ All modules imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_database_connection():
    """Test database connection and table creation"""
    print("\n🗄️ Testing database connection...")
    
    try:
        from app.database import create_tables, SessionLocal
        from sqlalchemy import text
        
        # Create tables
        create_tables()
        print("✅ Database tables created successfully")
        
        # Test connection
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        db.close()
        print("✅ Database connection successful")
        
        return True
    except Exception as e:
        print(f"❌ Database error: {e}")
        return False

def test_models():
    """Test model creation and validation"""
    print("\n📊 Testing models...")
    
    try:
        from app.models import Issue, Category, Priority, Status
        
        # Test enum values
        assert Category.BUG.value == "Bug"
        assert Priority.HIGH.value == "High"
        assert Status.OPEN.value == "Open"
        print("✅ Model enums working correctly")
        
        return True
    except Exception as e:
        print(f"❌ Model error: {e}")
        return False

def test_schemas():
    """Test Pydantic schemas"""
    print("\n🔍 Testing schemas...")
    
    try:
        from app.schemas import IssueCreate, IssueUpdate, IssueSearch
        
        # Test schema creation
        issue_data = {
            "title": "Test Issue",
            "description": "This is a test issue",
            "category": "Bug",
            "priority": "Medium",
            "status": "Open"
        }
        
        issue_create = IssueCreate(**issue_data)
        print("✅ IssueCreate schema working")
        
        search_params = IssueSearch(query="test", page=1, limit=10)
        print("✅ IssueSearch schema working")
        
        return True
    except Exception as e:
        print(f"❌ Schema error: {e}")
        return False

def test_crud_operations():
    """Test basic CRUD operations"""
    print("\n⚙️ Testing CRUD operations...")
    
    try:
        from app.crud import get_issue_stats
        from app.database import SessionLocal
        
        db = SessionLocal()
        stats = get_issue_stats(db)
        db.close()
        
        print("✅ CRUD operations working")
        return True
    except Exception as e:
        print(f"❌ CRUD error: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Starting Known Issue Database Tests...\n")
    
    tests = [
        test_imports,
        test_database_connection,
        test_models,
        test_schemas,
        test_crud_operations
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print(f"\n📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The application is ready to run.")
        print("\n🚀 To start the application, run: python run.py")
        print("📊 To add sample data, run: python sample_data.py")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
