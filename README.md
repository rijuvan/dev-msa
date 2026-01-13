# dev-msa - User Management System

A demonstration project showcasing common bug patterns and their fixes.

## Project Structure

```
/workspace
├── src/
│   ├── __init__.py
│   ├── database.py    # Database operations
│   ├── pagination.py  # Pagination utilities
│   └── analytics.py   # Analytics functions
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

## Bug Fixes Documentation

This codebase originally contained 3 common bug patterns that have been identified and fixed:

---

### Bug #1: SQL Injection Vulnerability (FIXED)

**Location**: `src/database.py`, `get_user_by_username()` method

**Type**: Security vulnerability

**Risk Level**: Critical

**Problem**:
User input was directly concatenated into the SQL query string, allowing attackers to execute arbitrary SQL commands.

```python
# VULNERABLE CODE (before fix)
query = "SELECT * FROM users WHERE username = '" + username + "'"
cursor.execute(query)
```

An attacker could input `' OR '1'='1` to bypass authentication and retrieve all users.

**Solution**:
Changed to parameterized queries using placeholders. The database driver properly escapes all user input.

```python
# SECURE CODE (after fix)
cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
```

---

### Bug #2: Off-by-One Error in Pagination (FIXED)

**Location**: `src/pagination.py`, `paginate()` function

**Type**: Logic error

**Impact**: Incorrect page counts, phantom empty pages, incorrect `has_next` values

**Problem**:
The total pages calculation always added 1, regardless of whether items divided evenly:

```python
# BUGGY CODE (before fix)
total_pages = (total_items // per_page) + 1

# Examples of incorrect results:
# 20 items / 10 per_page = 3 pages (wrong, should be 2)
# 10 items / 10 per_page = 2 pages (wrong, should be 1)
```

**Solution**:
Use ceiling division to correctly calculate total pages:

```python
# CORRECT CODE (after fix)
total_pages = (total_items + per_page - 1) // per_page

# Or equivalently: math.ceil(total_items / per_page)
# Or: -(-total_items // per_page)
```

---

### Bug #3: O(n²) Performance Issue (FIXED)

**Location**: `src/analytics.py`, `find_duplicate_emails()` function

**Type**: Performance issue

**Impact**: Extremely slow for large datasets

**Problem**:
Used nested loops to compare each user with every other user, resulting in O(n²) time complexity:

```python
# SLOW CODE (before fix) - O(n²)
for i in range(n):
    for j in range(i + 1, n):
        if users[i].get('email') == users[j].get('email'):
            # ...
```

For 10,000 users, this performs ~50,000,000 comparisons.

**Solution**:
Use a hash map (Counter) for single-pass O(n) complexity:

```python
# FAST CODE (after fix) - O(n)
email_counts = Counter(user.get('email') for user in users)
return [email for email, count in email_counts.items() if count > 1]
```

For 10,000 users, this performs ~10,000 operations - approximately 100x faster.

---

## Test Results

All 22 tests pass after the bug fixes:

```
tests/test_analytics.py: 8 passed
tests/test_database.py: 5 passed
tests/test_pagination.py: 9 passed
```
