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