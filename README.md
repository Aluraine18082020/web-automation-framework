# Web Automation Framework

A scalable web automation testing framework built with **Python**, **Pytest**, and **Selenium WebDriver** using the **Page Object Model (POM)** design pattern.

This framework is designed to be clean, maintainable, and easy to extend. It includes reporting, logging, screenshots on failure, multi-browser support, and headless execution.

---

# Features

- Selenium WebDriver
- Pytest
- Page Object Model (POM)
- Base Page abstraction
- Browser Manager
- Config management
- Logging
- Screenshot on test failure
- Allure Reporting
- Headless execution
- Parameterized test cases
- Easy to maintain structure

---

# Project Structure

```
web-automation-framework/
│
├── config/
│   └── config.py
│
├── data/
│   └── login_data.py
│
├── pages/
│   ├── base_page.py
│   └── login_page.py
│
├── reports/
│   ├── screenshots/
│   ├── allure-results/
│   └── allure-report/
│
├── tests/
│   └── test_login.py
│
├── utils/
│   ├── browserManager.py
│   └── logger.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

# Framework Architecture

```
Test Case
      │
      ▼
 Page Object
      │
      ▼
 Base Page
      │
      ▼
 Selenium WebDriver
      │
      ▼
 Browser
```

The goal of this architecture is to separate:

- Test logic
- UI interaction
- Browser management
- Test data
- Configuration

This makes the framework easier to maintain when the application changes.

---

# Technologies

- Python 3.x
- Selenium
- Pytest
- Allure Report
- Pytest HTML
- Logging
- Faker
- Pytest-xdist

---

# Installation

Clone repository

```bash
git clone <repository-url>
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

macOS/Linux

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running Tests

Run all tests

```bash
pytest
```

Verbose mode

```bash
pytest -v
```

Run with logs

```bash
pytest -v -s
```

Run with INFO logs

```bash
pytest -v -s --log-cli-level=INFO
```

---

# Browser Selection

Run Edge

```bash
pytest --browser=edge
```

---

# Headless Execution

Run browser without opening the UI.

```bash
pytest --headless
```

This mode is recommended for:

- Regression testing
- CI/CD
- Jenkins
- GitHub Actions

---

# Allure Report

Generate test results

```bash
pytest --alluredir=reports/allure-results
```

Open report

```bash
allure serve reports/allure-results
```

Generate static report

```bash
allure generate reports/allure-results -o reports/allure-report --clean
```

---

# Logging

Business-level logs are implemented to make test execution easier to understand.

Example

```
Open Login Page

Enter Username

Enter Password

Click Login Button

Verify Login Success
```

Logs can be viewed in the terminal using

```bash
pytest -v -s --log-cli-level=INFO
```

---

# Screenshot on Failure

Whenever a test fails, the framework automatically captures a screenshot.

Location

```
reports/screenshots/
```

This helps debugging failed executions.

---

# Configuration

Global configuration is stored inside

```
config/config.py
```

Example

```python
BASE_URL = "https://..."

BROWSER = "edge"

HEADLESS = False

IMPLICIT_WAIT = 5

EXPLICIT_WAIT = 10
```

---

# Browser Manager

Browser creation is centralized inside

```
utils/browserManager.py
```

Current supported browser

- Microsoft Edge

The Browser Manager is responsible for

- Browser initialization
- Headless mode
- Driver configuration
- Browser options

---

# Base Page

All page objects inherit from BasePage.

Provided reusable methods

- click()
- type()
- get_text()
- is_visible()
- wait_until_visible()
- wait_until_clickable()
- get_attribute()

This removes duplicated Selenium code.

---

# Page Object Model

Each page should contain

- Locators
- Page actions
- Page verifications

Example

```
LoginPage

- enter_username()

- enter_password()

- click_login()

- login()

- verify_login_success()

- verify_login_failed()
```

Tests should never interact with Selenium directly.

Instead of

```
driver.find_element(...)
```

Use

```
login.login(...)
```

This improves readability and maintainability.

---

# Test Data

Test data is separated from test logic.

Example

```
data/login_data.py
```

This follows the Data-Driven Testing approach.

Benefits

- Easier maintenance
- Cleaner test cases
- Reusable datasets
- Easier migration to JSON/Excel/Database

---

# Writing New Tests

Example

```python
def test_login(driver):
    login = LoginPage(driver)

    login.open()

    login.login(
        "student",
        "Password123"
    )

    login.verify_login_success(
        "Logged In Successfully"
    )
```

The test should only describe

- What is being tested

The Page Object should describe

- How it is executed

---

# Best Practices

✅ Keep Selenium code inside Page Objects.

✅ Keep assertions inside verification methods whenever appropriate.

✅ Store test data separately.

✅ Never duplicate locators.

✅ Use explicit waits.

✅ Avoid hardcoded sleep().

✅ Keep test cases independent.

✅ Always commit only passing tests.

---

# Git Workflow

After completing development

```bash
git add .

git commit -m "Add login automation"

git push
```

Always ensure

- All tests pass
- No failing test is committed
- Reports are not committed unless required

---

# Future Improvements

- JSON test data
- Excel-driven testing
- API utilities
- Parallel execution
- Jenkins integration
- GitHub Actions
- Docker execution
- Cross-browser execution
- Environment profiles (DEV/UAT/SIT/PROD)

---

# Author

Created as a scalable Selenium automation framework using Python and Pytest following industry best practices.