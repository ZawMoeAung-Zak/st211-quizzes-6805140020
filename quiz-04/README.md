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

## Review Questions and Answers

### 1. What goes before yield vs after yield in a fixture?

Code before yield performs the setup and prepares
resources for the test. Code after yield performs
the teardown and cleans up resources after the test.

### 2. When would you use scope="session" instead of the default?

Session scope is useful when an expensive resource,
such as a database connection, needs to be shared
across the entire test session instead of being
created for every test.

### 3. Why does a factory fixture return a function instead of an object?

A factory fixture returns a function so tests can
create multiple objects with different parameters
based on their individual requirements.

## Learning Summary

This lab focused on creating reusable fixtures, managing
setup and teardown, controlling fixture scopes, sharing
fixtures through conftest.py, and using factory fixtures
to generate customized test data.