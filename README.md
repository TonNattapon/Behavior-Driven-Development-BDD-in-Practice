# Behavior-Driven Development (BDD) in Practice

A practical implementation of Behavior-Driven Development using **Behave** and **Playwright** for automated browser testing.

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Project Structure](#project-structure)
- [Usage](#usage)
- [Writing BDD Tests](#writing-bdd-tests)
- [Running Tests](#running-tests)
- [Best Practices](#best-practices)
- [Contributing](#contributing)
- [License](#license)

## Overview

This project demonstrates how to write and execute Behavior-Driven Development (BDD) tests using:

- **Behave**: A BDD framework that reads plain-language feature files
- **Playwright**: A modern cross-browser automation library
- **Python**: The primary programming language

BDD bridges the gap between business stakeholders and technical teams by expressing test scenarios in human-readable language.

## Prerequisites

- Python 3.8 or higher
- Git
- A web browser (Chrome, Firefox, Safari, or Edge)

## Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd Behavior-Driven-Development-BDD-in-Practice
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers**
   ```bash
   python -m playwright install
   ```

## Project Structure

```
.
├── features/
│   ├── steps/
│   │   └── step_definitions.py    # Step implementations
│   └── *.feature                  # BDD feature files
├── tests/
│   └── conftest.py                # Test configuration and fixtures
├── pages/
│   └── page_objects.py            # Page Object Model classes
├── reports/                       # Test execution reports
├── .gitignore                     # Git ignore rules
├── README.md                      # This file
├── requirements.txt               # Python dependencies
└── behave.ini                     # Behave configuration
```

## Usage

### Running All Tests

```bash
behave
```

### Running Specific Feature

```bash
behave features/filename.feature
```

### Running with Tags

```bash
behave --tags=@smoke
behave --tags=@critical
```

### Running with Specific Format

```bash
behave --format=pretty          # Human-readable output
behave --format=json            # JSON output for CI/CD
behave --format=html            # HTML report
```

### Parallel Execution

```bash
pip install behave-parallel
behave-parallel -n 4  # Run tests with 4 workers
```

## Writing BDD Tests

### Feature File Example

```gherkin
Feature: User Authentication
  As a user
  I want to log in to the application
  So that I can access my account

  @smoke @critical
  Scenario: Successful login with valid credentials
    Given I navigate to the login page
    When I enter username "user@example.com"
    And I enter password "securePassword123"
    And I click the login button
    Then I should see the dashboard
    And the welcome message should display "Welcome, User"
```

### Step Definition Example

```python
from behave import given, when, then
from playwright.sync_api import sync_playwright

@given('I navigate to the login page')
def step_navigate_login(context):
    context.page.goto("https://example.com/login")

@when('I enter username "{username}"')
def step_enter_username(context, username):
    context.page.fill('input[name="username"]', username)

@then('I should see the dashboard')
def step_verify_dashboard(context):
    assert context.page.is_visible('div.dashboard')
```

## Running Tests

### Basic Execution

```bash
# Run all tests
behave

# Run with verbose output
behave -v

# Run with debug output
behave --debug
```

### Generating Reports

```bash
# Generate HTML report
behave --format=html -o reports/report.html

# Generate JSON report
behave --format=json -o reports/report.json
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Resources

- [Behave Documentation](https://behave.readthedocs.io/)
- [Playwright Python Documentation](https://playwright.dev/python/)
- [Cucumber/Gherkin Syntax](https://cucumber.io/docs/gherkin/)
- [BDD Best Practices](https://cucumber.io/docs/bdd/)
