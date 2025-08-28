# Testing Guide for Known Issue Database

This document explains how to run tests for the Known Issue Database application.

## Test Types

### 1. Unit Tests (Mock-based)
Unit tests use mocked database sessions to test CRUD operations without touching the actual database.

**File:** `tests/test_crud_simple.py`

**Run with:**
```bash
python3 test_crud_simple.py
```

**What it tests:**
- ✅ Create Issue
- ✅ Get Issue
- ✅ Get Issue Not Found
- ✅ Get Issues
- ✅ Search Issues Basic
- ✅ Search Issues with Filters
- ✅ Search Issues Pagination
- ✅ Update Issue
- ✅ Update Issue Not Found
- ✅ Delete Issue
- ✅ Delete Issue Not Found
- ✅ Get Issue Stats
- ✅ Search Issues Edge Cases

### 2. Integration Tests (Real Database)
Integration tests use the actual database to test end-to-end functionality.

**File:** `tests/test_integration.py`

**Run with:**
```bash
python3 test_integration.py
```

**What it tests:**
- Database table creation
- Complete issue lifecycle (CRUD operations)
- Search functionality with real data
- Statistics generation
- Pagination with actual database queries

### 3. API Tests (HTTP Endpoints)
Tests the web API endpoints to ensure they work correctly.

**File:** `tests/test_search.py`

**Run with:**
```bash
python3 test_search.py
```

**Prerequisites:** Server must be running on `http://localhost:8000`

**What it tests:**
- Basic search functionality
- Category filtering
- Priority filtering
- Status filtering
- Combined filters

## Test Dependencies

### Required for all tests:
- Python 3.7+
- The application code (`app/` directory)
- Sample data in the database

### Optional (for advanced testing):
```bash
pip install -r tests/test_requirements.txt
```

This installs:
- `pytest` - Advanced test framework
- `pytest-asyncio` - Async test support
- `pytest-cov` - Code coverage reporting
- `httpx` - HTTP client for API testing
- `requests` - HTTP library for API testing

## Running Tests with pytest

If you have pytest installed, you can run tests with more advanced features:

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run with coverage report
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_crud_simple.py

# Run specific test function
pytest tests/test_crud_simple.py::test_create_issue
```

## Test Configuration

The `pytest.ini` file configures:
- Test discovery patterns
- Output formatting
- Code coverage settings
- Custom markers

## Test Database

**Important:** Integration tests use the actual database and will create/delete test data. Make sure you're not running these tests against a production database.

The tests will:
1. Create test issues
2. Perform operations on them
3. Clean up by deleting test issues

## Test Results

### Expected Output for Unit Tests:
```
🧪 Running CRUD Tests...

✅ Create Issue - PASSED
✅ Get Issue - PASSED
✅ Get Issue Not Found - PASSED
...

🎯 Test Results: 13/13 tests passed
🎉 All tests passed! CRUD operations are working correctly.
```

### Expected Output for Integration Tests:
```
🧪 Running Integration Tests...

✅ Database Creation - PASSED
✅ Issue Lifecycle - PASSED
✅ Search Functionality - PASSED
...

🎯 Integration Test Results: 5/5 tests passed
🎉 All integration tests passed! CRUD operations work correctly with the database.
```

## Troubleshooting

### Common Issues:

1. **Import Errors**: Make sure you're running tests from the project root directory
2. **Database Errors**: Ensure the database file exists and is accessible
3. **Permission Errors**: Check file permissions for the database file
4. **Server Not Running**: For API tests, ensure the FastAPI server is running

### Debug Mode:

To see more detailed error information, you can modify the test files to include more verbose logging or run with Python's debugger:

```bash
python3 -m pdb test_crud_simple.py
```

## Adding New Tests

### Unit Test Template:
```python
def test_new_functionality():
    """Test description"""
    # Arrange
    mock_db = Mock()
    # ... setup mock data
    
    # Act
    result = function_under_test(mock_db, data)
    
    # Assert
    assert result is not None
    # ... more assertions
```

### Integration Test Template:
```python
def test_new_integration():
    """Test description"""
    db = SessionLocal()
    
    try:
        # Test logic here
        # ... perform operations
        
        # Assertions
        assert condition
        
    finally:
        db.close()
```

## Continuous Integration

These tests can be easily integrated into CI/CD pipelines:

```yaml
# Example GitHub Actions step
- name: Run Tests
  run: |
    python3 tests/test_crud_simple.py
    python3 tests/test_integration.py
```

## Code Coverage

To generate code coverage reports:

```bash
# Install coverage tools
pip install pytest-cov

# Run tests with coverage
pytest --cov=app --cov-report=html --cov-report=term-missing

# View HTML report
open htmlcov/index.html
```

This will show you which parts of your code are tested and which need more test coverage.
