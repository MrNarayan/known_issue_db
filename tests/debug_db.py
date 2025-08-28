#!/usr/bin/env python3
"""
Debug script to check database contents
"""

import sys
import os

# Add the app directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'app'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.database import SessionLocal
from app.models import Issue, Category, Priority, Status

def debug_database():
    """Debug database contents"""
    print("🔍 Debugging database contents...")
    
    db = SessionLocal()
    
    try:
        # Get all issues
        issues = db.query(Issue).all()
        
        print(f"\nFound {len(issues)} issues in database")
        
        if issues:
            # Check first issue
            issue = issues[0]
            print(f"\nFirst issue:")
            print(f"  ID: {issue.id}")
            print(f"  Title: {issue.title}")
            print(f"  Category: {issue.category} (type: {type(issue.category)})")
            print(f"  Priority: {issue.priority} (type: {type(issue.priority)})")
            print(f"  Status: {issue.status} (type: {type(issue.status)})")
            
            # Check enum values
            print(f"\nEnum values:")
            print(f"  Category.BUG: {Category.BUG} (value: {Category.BUG.value})")
            print(f"  Priority.HIGH: {Priority.HIGH} (value: {Priority.HIGH.value})")
            print(f"  Status.OPEN: {Status.OPEN} (value: {Status.OPEN.value})")
            
            # Test enum conversion
            print(f"\nTesting enum conversion:")
            try:
                cat_enum = Category("Bug")
                print(f"  Category('Bug') -> {cat_enum}")
            except Exception as e:
                print(f"  Category('Bug') -> Error: {e}")
            
            try:
                pri_enum = Priority("High")
                print(f"  Priority('High') -> {pri_enum}")
            except Exception as e:
                print(f"  Priority('High') -> Error: {e}")
            
            try:
                stat_enum = Status("Open")
                print(f"  Status('Open') -> {stat_enum}")
            except Exception as e:
                print(f"  Status('Open') -> Error: {e}")
            
            # Check all unique values in database
            print(f"\nUnique values in database:")
            categories = db.query(Issue.category).distinct().all()
            print(f"  Categories: {[c[0] for c in categories]}")
            
            priorities = db.query(Issue.priority).distinct().all()
            print(f"  Priorities: {[p[0] for p in priorities]}")
            
            statuses = db.query(Issue.status).distinct().all()
            print(f"  Statuses: {[s[0] for s in statuses]}")
            
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    debug_database()
