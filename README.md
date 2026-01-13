# dev-msa - User Management System

A demonstration project showcasing common bug patterns and their fixes.

## Project Structure

```
/workspace
├── src/
│   ├── __init__.py
│   ├── database.py    # Database operations (contains SQL injection bug)
│   ├── pagination.py  # Pagination utilities (contains off-by-one bug)
│   └── analytics.py   # Analytics functions (contains O(n²) performance bug)
├── tests/
│   ├── test_database.py
│   ├── test_pagination.py
│   └── test_analytics.py
├── requirements.txt
└── README.md
```

## Running Tests

```bash
# Install dependencies
pip install -r requirements.txt

# Run all tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_database.py -v
```

## Bug Documentation

This codebase contains 3 intentional bugs that demonstrate common issues:

### Bug #1: SQL Injection Vulnerability (Security)
- **Location**: `src/database.py`, `get_user_by_username()` method
- **Type**: Security vulnerability
- **Risk**: Critical - allows attackers to execute arbitrary SQL

### Bug #2: Off-by-One Error (Logic)
- **Location**: `src/pagination.py`, `paginate()` function
- **Type**: Logic error
- **Impact**: Incorrect page counts, phantom empty pages

### Bug #3: O(n²) Algorithm (Performance)
- **Location**: `src/analytics.py`, `find_duplicate_emails()` function
- **Type**: Performance issue
- **Impact**: Extremely slow for large datasets
