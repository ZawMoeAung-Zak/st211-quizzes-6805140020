# Lab 1: Testing Fundamentals and Your First Automated Test

**Course:** 192-211 Automated Software Testing  
**University:** Siam University  
**Student:** Zaw Moe Aung  
**Student ID:** 6805140020

## Overview

This lab introduces automated software testing using Python and pytest. It demonstrates basic assertions, calculator testing, the Arrange-Act-Assert pattern, and exception handling.

## Files

- `calculator.py` – Basic calculator functions.
- `test_first.py` – Basic arithmetic, string, and list tests.
- `test_calculator.py` – Tests for calculator operations.
- `test_exceptions.py` – Exception and edge case tests.
- `requirements.txt` – Required Python dependency.

## Installation

```bash
python -m pip install -r requirements.txt
```

## Running Tests

```bash
python -m pytest -v
```

## Test Results

- Total tests: 12
- Passed: 12
- Failed: 0

## Review Questions and Answers

### 1. What naming rule must a test function follow for pytest to find it?

The function name must start with `test_` so pytest can
automatically discover and execute it.

### 2. What does the AAA pattern stand for?

AAA stands for Arrange, Act, and Assert. Arrange prepares
the test data, Act executes the function, and Assert
checks the expected result.

### 3. How do you test that a function correctly raises an exception?

Use `pytest.raises()` with the expected exception type
to verify that the function raises the correct exception.

## Learning Summary

This lab introduced automated testing fundamentals,
basic assertions, exception testing, and the
Arrange-Act-Assert pattern using pytest.