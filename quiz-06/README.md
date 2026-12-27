# Quiz 06: Mocking and Test Doubles

## Course
192-211 Automated Software Testing

## Overview
This lab demonstrates mocking, dependency injection,
patching dependencies, verifying mock calls, simulating
exceptions, and controlling side effects using unittest.mock.

## Files
- weather.py - Weather description functions
- test_problem.py - Testing without mocking
- test_solution_preview.py - Testing with mocking
- test_mock_basics.py - Basic mock objects
- payment.py - Payment gateway and order processor
- test_payment.py - Dependency injection tests
- test_return_values.py - Multiple return values
- notifications.py - Email notification functions
- test_notifications.py - Mocked email tests
- date_utils.py - Year and report name functions
- test_date_utils.py - Mocked year tests
- test_patch_decorator.py - Patch decorator examples
- test_patch_method.py - Patching class methods
- test_verify_calls.py - Mock call verification
- test_verify_payment.py - Payment interaction tests
- test_mock_exceptions.py - Simulated exceptions
- retry.py - Retry logic
- test_retry.py - Retry success and failure tests
- test_mock_time.py - Mocking the clock
- test_side_effect_func.py - Dynamic side effects

## Requirements
- Python 3
- pytest
- unittest.mock (Python standard library)

## Running Tests
```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

## Test Results
- 24 passed

All tests run without requiring real payment services,
email servers, or external network connections.

## Review Questions and Answers

### 1. Why should you mock a payment gateway in tests? Give two distinct reasons.

Mocking prevents real financial transactions during
testing. It also allows tests to run reliably without
depending on external payment services or network connections.

### 2. What is the difference between return_value and side_effect?

return_value specifies a fixed value returned by a mock.
side_effect allows a mock to raise exceptions, return
a sequence of values, or execute a custom function.

### 3. Module app does 'import requests' and calls requests.get. What do you patch?

Patch app.requests.get because dependencies should
be patched where they are used rather than where
they are originally defined.

### 4. Why can a mistyped assertion method make a test pass, and how do you prevent it?

A mock may create a new mock attribute for a mistyped
method instead of performing an actual assertion.
Using correct assertion names and modern Mock safeguards
helps prevent this problem.

### 5. Name one thing you should NOT mock, and say why.

The actual code being tested should not be mocked
because doing so would prevent the test from verifying
its real behavior.

## Learning Summary

This lab focused on using mock objects, replacing
external dependencies, patching functions and methods,
verifying mock interactions, and simulating exceptions
and side effects to test software in isolation.