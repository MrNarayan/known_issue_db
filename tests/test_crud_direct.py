#!/usr/bin/env python3
"""
Test CRUD search function directly
"""

import sys
import os

# Add the app directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'app'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.database import SessionLocal
from app.schemas import IssueSearch
from app import crud

def test_crud_direct():
    """Test CRUD search function directly"""
    print("🧪 Testing CRUD search function directly...")
    
    db = SessionLocal()
    
    try:
        # Test 1: Search with no filters
        print("\n1. Testing search with no filters...")
        search_params = IssueSearch(page=1, limit=10)
        result = crud.search_issues(db, search_params)
        print(f"✅ Success: Found {result.total} issues")
        
        # Test 2: Search with query only
        print("\n2. Testing search with query only...")
        search_params = IssueSearch(query="test", page=1, limit=10)
        result = crud.search_issues(db, search_params)
        print(f"✅ Success: Found {result.total} issues")
        
        # Test 3: Search with category filter
        print("\n3. Testing search with category filter...")
        search_params = IssueSearch(category="Bug", page=1, limit=10)
        result = crud.search_issues(db, search_params)
        print(f"✅ Success: Found {result.total} issues")
        
        # Test 4: Search with priority filter
        print("\n4. Testing search with priority filter...")
        search_params = IssueSearch(priority="High", page=1, limit=10)
        result = crud.search_issues(db, search_params)
        print(f"✅ Success: Found {result.total} issues")
        
        # Test 5: Search with status filter
        print("\n5. Testing search with status filter...")
        search_params = IssueSearch(status="Open", page=1, limit=10)
        result = crud.search_issues(db, search_params)
        print(f"✅ Success: Found {result.total} issues")
        
        # Test 6: Combined search
        print("\n6. Testing combined search...")
        search_params = IssueSearch(
            query="bug",
            category="Bug",
            priority="High",
            page=1,
            limit=10
        )
        result = crud.search_issues(db, search_params)
        print(f"✅ Success: Found {result.total} issues")
        
        print("\n🎯 All CRUD tests passed!")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    test_crud_direct()
