# Quiz 04: Fixtures and Test Data Management

## Course
192-211 Automated Software Testing

## Overview
This lab demonstrates pytest fixtures, setup and teardown,
fixture scopes, shared fixtures, and factory fixtures.

## Files
- bank.py - BankAccount implementation
- test_before.py - Tests without fixtures
- test_after.py - Tests using fixtures
- test_teardown.py - Setup and teardown
- test_db_style.py - Database-style fixture
- test_scope.py - Function and module fixture scopes
- test_session.py - Session-scoped fixture
- conftest.py - Shared fixtures
- test_shared_a.py - Shared account fixture tests
- test_shared_b.py - Shared user and account fixture tests
- test_factory.py - Factory fixtures
- test_factory_advanced.py - Factory fixtures with defaults and tracking

## Requirements
- Python 3
- pytest

## Running Tests
```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

## Test Results
- 22 passed