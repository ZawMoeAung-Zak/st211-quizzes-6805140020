# Lab 3: Assertions and Test Organization

**Course:** 192-211 Automated Software Testing  
**University:** Siam University

## Overview

This lab covers advanced assertions, test organization,
custom markers, skipped tests, expected failures,
and pytest configuration.

## Files

- test_collections.py - Collection assertions
- test_floats.py - Floating-point comparisons
- shopping.py - Shopping cart implementation
- test_shopping.py - Test class organization
- test_markers.py - Custom test markers
- test_skips.py - Skipped and conditional tests
- test_xfail.py - Expected failure tests
- pytest.ini - Pytest configuration

## Requirements

- Python 3
- pytest

## Running Tests

    python -m pip install -r requirements.txt
    python -m pytest

## Test Results

- 15 passed
- 1 skipped
- 1 xfailed
- 1 xpassed

The skipped and expected failure tests are intentional
examples demonstrating pytest features.

## Review Questions and Answers

### 1. Why use pytest.approx when comparing floats?

Floating-point calculations can produce small rounding
errors. Using pytest.approx allows us to compare values
within an acceptable tolerance instead of requiring
exact equality.

### 2. What is the difference between skip and xfail?

Skip prevents a test from running, while xfail marks
a test that is expected to fail. If an xfail test
unexpectedly passes, pytest reports it as XPASS.

### 3. What does --strict-markers protect against?

The --strict-markers option prevents the use of unknown
or undeclared markers. It helps detect spelling mistakes
and incorrect marker names.

## Learning Summary

This lab focused on using different assertion techniques,
organizing tests into classes, applying pytest markers,
and managing skipped tests and expected failures.