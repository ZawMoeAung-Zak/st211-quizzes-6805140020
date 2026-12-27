# Lab 07: Code Coverage and Quality Metrics

## Course
192-211 Automated Software Testing

## Overview
This lab demonstrates code coverage measurement,
coverage reports, identifying untested code, branch
coverage, coverage configuration, and the limitations
of coverage using pytest-cov.

## Files
- shipping.py - Shipping calculation functions
- test_shipping.py - Initial partial tests
- test_shipping_complete.py - Complete shipping tests
- access.py - User access control function
- test_access_weak.py - Basic access control tests
- test_access_complete.py - Complete access control tests
- utils.py - Coverage exclusion example
- test_misleading.py - Example of weak assertions
- .coveragerc - Coverage configuration

## Requirements
- Python 3
- pytest
- pytest-cov

## Running Tests

Install dependencies:
```bash
python -m pip install -r requirements.txt
```

Run all tests:
```bash
python -m pytest -v
```

Run shipping coverage:
```bash
python -m pytest --cov=shipping test_shipping_complete.py
```

Run branch coverage:
```bash
python -m pytest --cov=access --cov-branch test_access_complete.py
```

Generate an HTML report:
```bash
python -m pytest --cov=shipping --cov-report=html test_shipping_complete.py
```

## Test Results

- Total tests: 14 passed
- Initial shipping coverage: 73%
- Complete shipping coverage: 100%
- Weak access line coverage: 100%
- Weak access branch coverage: 100%
- Complete access branch coverage: 100%
- Minimum coverage threshold: 80%
- Misleading test coverage: 58.82%

The shipping coverage improved from 73% to 100%.
The misleading test passed but intentionally failed
the minimum coverage requirement.

Both access test suites achieved 100% branch coverage,
but the complete suite verified more input combinations.

## Review Questions and Answers

### 1. What is the difference between line and branch coverage?

Line coverage measures whether executable lines of
code have been executed. Branch coverage measures
whether the different outcomes of decision points
have been executed.

### 2. Why can a test achieve coverage while testing nothing?

Coverage measures code execution rather than correctness.
A test can execute code without using meaningful
assertions to verify the expected results.

### 3. What does --cov-fail-under do and why is it useful in CI?

The --cov-fail-under option fails the test run when
coverage falls below a specified percentage. It helps
CI pipelines enforce minimum coverage requirements.

## Learning Summary

This lab focused on measuring code coverage, identifying
untested statements, generating HTML reports, applying
branch coverage, and enforcing minimum coverage thresholds.

It also demonstrated that high coverage alone does not
guarantee test quality without meaningful assertions.