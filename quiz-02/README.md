# Lab 2: Writing Effective Test Cases

**Course:** 192-211 Automated Software Testing  
**University:** Siam University  
**Student:** Zaw Moe Aung  
**Student ID:** 6805140020

## Overview

This lab focuses on writing effective automated test cases using Python and pytest.

## Learning Objectives

- Apply the Arrange, Act, Assert (AAA) pattern.
- Understand test independence.
- Test edge cases and boundary values.
- Write descriptive test names.
- Apply positive and negative testing.

## Lab Contents

| File | Description |
|---|---|
| bank.py | Bank account operations |
| test_bank.py | AAA pattern testing |
| test_bad_example.py | Example of poor test design |
| test_dependent.py | Shared state and dependent tests |
| test_independent.py | Independent test cases |
| grades.py | Grade calculation |
| test_grades.py | Boundary value testing |
| test_named.py | Descriptive test names |
| validators.py | Email and age validation |
| test_positive.py | Valid input testing |
| test_negative.py | Invalid input testing |

## Installation

`python -m pip install -r requirements.txt`

## Running the Tests

`python -m pytest -v`

## Test Results

- Total tests: 25
- Passed: 25
- Failed: 0

The dependent tests intentionally demonstrate poor test design and may fail when executed individually.

## Review Questions and Answers

### 1. Why must tests be independent of each other?

Tests must be independent so they can run individually
or in any order without affecting each other's results.
This makes testing more reliable and repeatable.

### 2. A function accepts scores 0-100. What boundary values should you test?

The boundary values are -1, 0, 1, 99, 100, and 101.
These values check the valid limits and whether values
outside the accepted range are correctly rejected.

### 3. What is the difference between positive and negative testing?

Positive testing checks whether valid inputs produce
the expected results. Negative testing checks whether
invalid inputs are correctly rejected or handled.

## Learning Summary

This lab focused on writing clear and independent test
cases, applying boundary value analysis, and using
positive and negative testing techniques to improve
software reliability.