# Quiz 05: Parameterized and Data-Driven Testing

## Course
192-211 Automated Software Testing

## Overview
This lab demonstrates parameterized testing, multiple parameters,
custom test IDs, parameterized fixtures, and data-driven testing
using JSON and CSV files.

## Files
- mathutils.py - Mathematical functions
- test_param.py - Basic parameterized tests
- test_factorial.py - Parameterized factorial tests
- test_multi.py - Multiple parameter combinations
- discount.py - Discount calculation
- test_discount.py - Discount calculation tests
- test_discount_errors.py - Invalid discount tests
- test_default_ids.py - Default parameter IDs
- test_custom_ids.py - Custom parameter IDs
- test_param_ids.py - Individual test case IDs
- test_param_marks.py - Expected failure example
- test_param_fixture.py - Parameterized fixtures
- test_browsers.py - Simulated browser fixture tests
- test_cases.json - JSON test data
- test_data_driven.py - JSON data-driven tests
- logins.csv - CSV test data
- validate.py - Login field validation
- test_csv_driven.py - CSV data-driven tests

## Requirements
- Python 3
- pytest

## Running Tests
Run the following commands from the quiz-05 directory:

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

## Test Results
- 57 passed
- 1 xfailed

The expected failure is intentional and demonstrates
the use of pytest.mark.xfail.

## Review Questions and Answers

### 1. If you stack parametrize with 3 values and 4 values, how many tests run?

A total of 12 tests run (3 x 4) because every value
from the first parameter set is combined with every
value from the second parameter set.

### 2. Why add custom IDs to parameterized cases?

Custom IDs make test results easier to read and help
identify which specific test case failed without
having to look up its input values.

### 3. What is the difference between @pytest.mark.parametrize on a test and fixture(params=...) on a fixture?

@pytest.mark.parametrize applies multiple inputs to
a specific test function. A parameterized fixture
provides multiple configurations to every test that
uses that fixture.

### 4. What advantage does data-driven testing give a non-programmer on the QA team?

It allows non-programmers to add or modify test cases
using external CSV or JSON files without changing
the Python test code.

## Learning Summary

This lab focused on parameterizing test cases,
combining multiple input values, assigning custom
test IDs, using parameterized fixtures, and loading
external test data from CSV and JSON files.