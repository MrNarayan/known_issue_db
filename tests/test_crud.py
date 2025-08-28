#!/usr/bin/env python3
"""
Comprehensive tests for CRUD operations in the Known Issue Database
"""

import sys
import os
import pytest
from datetime import datetime
from unittest.mock import Mock, patch

# Add the app directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'app'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.database import get_db, create_tables
from app.models import Issue, Category, Priority, Status
from app.schemas import IssueCreate, IssueUpdate, IssueSearch
from app import crud

class TestCRUD:
    """Test class for CRUD operations"""
    
    def setup_method(self):
        """Setup method that runs before each test"""
        # Create a mock database session
        self.mock_db = Mock()
        
        # Sample issue data for testing
        self.sample_issue_data = {
            "title": "Test Issue",
            "description": "This is a test issue for testing purposes",
            "category": Category.BUG,
            "priority": Priority.MEDIUM,
            "status": Status.OPEN,
            "tags": "test, crud, unit-test",
            "resolution": None
        }
        
        # Sample issue for testing
        self.sample_issue = Issue(
            id=1,
            title="Test Issue",
            description="This is a test issue for testing purposes",
            category=Category.BUG,
            priority=Priority.MEDIUM,
            status=Status.OPEN,
            tags="test, crud, unit-test",
            resolution=None,
            created_date=datetime.now(),
            updated_date=None
        )

    def test_create_issue_success(self):
        """Test successful issue creation"""
        # Arrange
        issue_create = IssueCreate(**self.sample_issue_data)
        self.mock_db.add.return_value = None
        self.mock_db.commit.return_value = None
        self.mock_db.refresh.return_value = None
        
        # Act
        result = crud.create_issue(self.mock_db, issue_create)
        
        # Assert
        assert result is not None
        assert result.title == "Test Issue"
        assert result.category == Category.BUG
        assert result.priority == Priority.MEDIUM
        assert result.status == Status.OPEN
        self.mock_db.add.assert_called_once()
        self.mock_db.commit.assert_called_once()
        self.mock_db.refresh.assert_called_once()

    def test_create_issue_database_error(self):
        """Test issue creation with database error"""
        # Arrange
        issue_create = IssueCreate(**self.sample_issue_data)
        self.mock_db.add.side_effect = Exception("Database error")
        
        # Act & Assert
        with pytest.raises(Exception) as exc_info:
            crud.create_issue(self.mock_db, issue_create)
        assert "Database error" in str(exc_info.value)

    def test_get_issue_success(self):
        """Test successful issue retrieval by ID"""
        # Arrange
        self.mock_db.query.return_value.filter.return_value.first.return_value = self.sample_issue
        
        # Act
        result = crud.get_issue(self.mock_db, 1)
        
        # Assert
        assert result is not None
        assert result.id == 1
        assert result.title == "Test Issue"
        self.mock_db.query.assert_called_once_with(Issue)

    def test_get_issue_not_found(self):
        """Test issue retrieval when issue doesn't exist"""
        # Arrange
        self.mock_db.query.return_value.filter.return_value.first.return_value = None
        
        # Act
        result = crud.get_issue(self.mock_db, 999)
        
        # Assert
        assert result is None

    def test_get_issues_success(self):
        """Test successful retrieval of multiple issues"""
        # Arrange
        issues = [self.sample_issue]
        self.mock_db.query.return_value.offset.return_value.limit.return_value.all.return_value = issues
        
        # Act
        result = crud.get_issues(self.mock_db, skip=0, limit=10)
        
        # Assert
        assert len(result) == 1
        assert result[0].title == "Test Issue"
        self.mock_db.query.assert_called_once_with(Issue)

    def test_search_issues_with_query(self):
        """Test search issues with text query"""
        # Arrange
        search_params = IssueSearch(query="test", page=1, limit=10)
        self.mock_db.query.return_value.filter.return_value.filter.return_value.filter.return_value.filter.return_value.filter.return_value.filter.return_value.count.return_value = 1
        self.mock_db.query.return_value.filter.return_value.filter.return_value.filter.return_value.filter.return_value.filter.return_value.offset.return_value.limit.return_value.all.return_value = [self.sample_issue]
        
        # Act
        result = crud.search_issues(self.mock_db, search_params)
        
        # Assert
        assert result.total == 1
        assert result.page == 1
        assert result.limit == 10
        assert len(result.issues) == 1

    def test_search_issues_with_category_filter(self):
        """Test search issues with category filter"""
        # Arrange
        search_params = IssueSearch(category="Bug", page=1, limit=10)
        self.mock_db.query.return_value.filter.return_value.count.return_value = 1
        self.mock_db.query.return_value.filter.return_value.offset.return_value.limit.return_value.all.return_value = [self.sample_issue]
        
        # Act
        result = crud.search_issues(self.mock_db, search_params)
        
        # Assert
        assert result.total == 1
        assert len(result.issues) == 1

    def test_search_issues_with_priority_filter(self):
        """Test search issues with priority filter"""
        # Arrange
        search_params = IssueSearch(priority="High", page=1, limit=10)
        self.mock_db.query.return_value.filter.return_value.count.return_value = 1
        self.mock_db.query.return_value.filter.return_value.offset.return_value.limit.return_value.all.return_value = [self.sample_issue]
        
        # Act
        result = crud.search_issues(self.mock_db, search_params)
        
        # Assert
        assert result.total == 1
        assert len(result.issues) == 1

    def test_search_issues_with_status_filter(self):
        """Test search issues with status filter"""
        # Arrange
        search_params = IssueSearch(status="Open", page=1, limit=10)
        self.mock_db.query.return_value.filter.return_value.count.return_value = 1
        self.mock_db.query.return_value.filter.return_value.offset.return_value.limit.return_value.all.return_value = [self.sample_issue]
        
        # Act
        result = crud.search_issues(self.mock_db, search_params)
        
        # Assert
        assert result.total == 1
        assert len(result.issues) == 1

    def test_search_issues_with_tags_filter(self):
        """Test search issues with tags filter"""
        # Arrange
        search_params = IssueSearch(tags="test", page=1, limit=10)
        self.mock_db.query.return_value.filter.return_value.count.return_value = 1
        self.mock_db.query.return_value.filter.return_value.offset.return_value.limit.return_value.all.return_value = [self.sample_issue]
        
        # Act
        result = crud.search_issues(self.mock_db, search_params)
        
        # Assert
        assert result.total == 1
        assert len(result.issues) == 1

    def test_search_issues_with_invalid_category(self):
        """Test search issues with invalid category (should skip filter)"""
        # Arrange
        search_params = IssueSearch(category="InvalidCategory", page=1, limit=10)
        self.mock_db.query.return_value.count.return_value = 1
        self.mock_db.query.return_value.offset.return_value.limit.return_value.all.return_value = [self.sample_issue]
        
        # Act
        result = crud.search_issues(self.mock_db, search_params)
        
        # Assert
        assert result.total == 1
        assert len(result.issues) == 1

    def test_search_issues_pagination(self):
        """Test search issues pagination"""
        # Arrange
        search_params = IssueSearch(page=2, limit=5)
        self.mock_db.query.return_value.count.return_value = 15
        self.mock_db.query.return_value.offset.return_value.limit.return_value.all.return_value = []
        
        # Act
        result = crud.search_issues(self.mock_db, search_params)
        
        # Assert
        assert result.total == 15
        assert result.page == 2
        assert result.limit == 5
        assert result.pages == 3  # 15 items / 5 per page = 3 pages

    def test_update_issue_success(self):
        """Test successful issue update"""
        # Arrange
        update_data = IssueUpdate(title="Updated Title", priority=Priority.HIGH)
        self.mock_db.query.return_value.filter.return_value.first.return_value = self.sample_issue
        self.mock_db.commit.return_value = None
        self.mock_db.refresh.return_value = None
        
        # Act
        result = crud.update_issue(self.mock_db, 1, update_data)
        
        # Assert
        assert result is not None
        assert result.title == "Updated Title"
        assert result.priority == Priority.HIGH
        self.mock_db.commit.assert_called_once()
        self.mock_db.refresh.assert_called_once()

    def test_update_issue_not_found(self):
        """Test issue update when issue doesn't exist"""
        # Arrange
        update_data = IssueUpdate(title="Updated Title")
        self.mock_db.query.return_value.filter.return_value.first.return_value = None
        
        # Act
        result = crud.update_issue(self.mock_db, 999, update_data)
        
        # Assert
        assert result is None

    def test_delete_issue_success(self):
        """Test successful issue deletion"""
        # Arrange
        self.mock_db.query.return_value.filter.return_value.first.return_value = self.sample_issue
        self.mock_db.delete.return_value = None
        self.mock_db.commit.return_value = None
        
        # Act
        result = crud.delete_issue(self.mock_db, 1)
        
        # Assert
        assert result is True
        self.mock_db.delete.assert_called_once_with(self.sample_issue)
        self.mock_db.commit.assert_called_once()

    def test_delete_issue_not_found(self):
        """Test issue deletion when issue doesn't exist"""
        # Arrange
        self.mock_db.query.return_value.filter.return_value.first.return_value = None
        
        # Act
        result = crud.delete_issue(self.mock_db, 999)
        
        # Assert
        assert result is False

    def test_get_issue_stats_success(self):
        """Test successful retrieval of issue statistics"""
        # Arrange
        self.mock_db.query.return_value.count.return_value = 10
        self.mock_db.query.return_value.filter.return_value.count.return_value = 5
        
        # Act
        result = crud.get_issue_stats(self.mock_db)
        
        # Assert
        assert result["total"] == 10
        assert result["open"] == 5
        assert result["resolved"] == 5
        assert "by_priority" in result
        assert "by_category" in result

    def test_get_issue_stats_empty_database(self):
        """Test issue statistics with empty database"""
        # Arrange
        self.mock_db.query.return_value.count.return_value = 0
        self.mock_db.query.return_value.filter.return_value.count.return_value = 0
        
        # Act
        result = crud.get_issue_stats(self.mock_db)
        
        # Assert
        assert result["total"] == 0
        assert result["open"] == 0
        assert result["resolved"] == 0

    def test_search_issues_no_filters(self):
        """Test search issues with no filters applied"""
        # Arrange
        search_params = IssueSearch(page=1, limit=10)
        self.mock_db.query.return_value.count.return_value = 5
        self.mock_db.query.return_value.offset.return_value.limit.return_value.all.return_value = [self.sample_issue] * 5
        
        # Act
        result = crud.search_issues(self.mock_db, search_params)
        
        # Assert
        assert result.total == 5
        assert result.page == 1
        assert result.limit == 10
        assert len(result.issues) == 5

    def test_search_issues_combined_filters(self):
        """Test search issues with multiple filters combined"""
        # Arrange
        search_params = IssueSearch(
            query="test",
            category="Bug",
            priority="High",
            status="Open",
            tags="important",
            page=1,
            limit=10
        )
        self.mock_db.query.return_value.filter.return_value.filter.return_value.filter.return_value.filter.return_value.filter.return_value.filter.return_value.count.return_value = 2
        self.mock_db.query.return_value.filter.return_value.filter.return_value.filter.return_value.filter.return_value.filter.return_value.filter.return_value.offset.return_value.limit.return_value.all.return_value = [self.sample_issue] * 2
        
        # Act
        result = crud.search_issues(self.mock_db, search_params)
        
        # Assert
        assert result.total == 2
        assert len(result.issues) == 2

    def test_search_issues_edge_cases(self):
        """Test search issues with edge case values"""
        # Test with empty string query
        search_params = IssueSearch(query="", page=1, limit=10)
        self.mock_db.query.return_value.count.return_value = 0
        self.mock_db.query.return_value.offset.return_value.limit.return_value.all.return_value = []
        
        result = crud.search_issues(self.mock_db, search_params)
        assert result.total == 0
        
        # Test with None values
        search_params = IssueSearch(query=None, category=None, page=1, limit=10)
        self.mock_db.query.return_value.count.return_value = 5
        self.mock_db.query.return_value.offset.return_value.limit.return_value.all.return_value = [self.sample_issue] * 5
        
        result = crud.search_issues(self.mock_db, search_params)
        assert result.total == 5

if __name__ == "__main__":
    # Run tests with pytest if available
    try:
        pytest.main([__file__, "-v"])
    except ImportError:
        print("pytest not available. Install with: pip install pytest")
        print("Running basic tests...")
        
        # Basic test runner
        test_instance = TestCRUD()
        for method_name in dir(test_instance):
            if method_name.startswith('test_'):
                method = getattr(test_instance, method_name)
                if callable(method):
                    try:
                        test_instance.setup_method()
                        method()
                        print(f"✅ {method_name} passed")
                    except Exception as e:
                        print(f"❌ {method_name} failed: {e}")
