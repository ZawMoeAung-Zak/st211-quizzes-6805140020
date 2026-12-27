# ST211 – Automated Software Testing (AST)

## Student Information

- **Student Name:** Zaw Moe Aung
- **Student ID:** 6805140020
- **Course:** 192-211 Automated Software Testing

## Repository Overview

This repository contains my laboratory exercises and
assignments for the Automated Software Testing course.

The purpose of this repository is to demonstrate my
understanding of software testing principles and develop
practical automated testing skills using Python.

## Laboratory Exercises

| Lab | Topic | Directory |
|---|---|---|
| Lab 01 | Testing Fundamentals and First Automated Test | [View Lab](quiz-01/) |
| Lab 02 | Writing Effective Test Cases | [View Lab](quiz-02/) |
| Lab 03 | Assertions and Test Organization | [View Lab](quiz-03/) |
| Lab 04 | Fixtures and Test Data Management | [View Lab](quiz-04/) |
| Lab 05 | Parameterized and Data-Driven Testing | [View Lab](quiz-05/) |
| Lab 06 | Mocking and Test Doubles | [View Lab](quiz-06/) |
| Lab 07 | Code Coverage and Quality Metrics | [View Lab](quiz-07/) |

## Additional Assignment

- [Roman Numerals: Conversion and Unit Testing](roman-numerals/)

## Technologies and Tools

- Python
- pytest
- unittest.mock
- pytest-cov
- Visual Studio Code
- Git and GitHub

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/ZawMoeAung-Zak/st211-quizzes-6805140020.git
cd st211-quizzes-6805140020
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 4. Navigate to the desired lab

For example, to run Lab 01:

```bash
cd quiz-01
```

Replace `quiz-01` with the corresponding lab directory
(`quiz-01` to `quiz-07`) when running other labs.

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the tests

```bash
python -m pytest -v
```

Refer to each lab's README for specific testing
instructions, test results, and coverage commands.

## Learning Outcomes

- Understanding automated software testing fundamentals.
- Writing effective and independent test cases.
- Organizing tests using assertions and markers.
- Managing test data using fixtures.
- Applying parameterized and data-driven testing.
- Using mock objects and test doubles.
- Measuring code coverage and evaluating test quality.
- Improving software reliability through automated testing.

## Learning Summary

Through these laboratory exercises, I developed practical
experience in writing, organizing, and executing automated
tests using Python.

Each lab demonstrates different testing techniques and
includes test files, documentation, review questions,
and learning summaries.