# Selenium UI Automation Framework for E-commerce Workflow

A robust, resume-worthy UI automation mini-framework built using **Python, Selenium, and pytest**. This project automates a realistic end-to-end e-commerce flow on the [SauceDemo](https://www.saucedemo.com/) application.

## 🚀 Features

- **Page Object Model (POM):** Clean separation of test logic and page-specific actions.
- **Robust Synchronization:** Uses explicit waits and URL-based navigation checks to ensure stability.
- **Cross-Browser Ready:** Configured for Chrome with support for headless mode.
- **Rich Reporting:** Generates detailed HTML test reports with `pytest-html`.
- **Automatic Debugging:** Captures screenshots automatically upon test failure.
- **Data-Driven Testing:** Utilizes `pytest.mark.parametrize` for verifying multiple login scenarios.

## 📁 Project Structure

```text
selenium-ui-automation/
│
├── pages/               # Page Object classes
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/               # Test suites
│   ├── test_login.py
│   └── test_checkout.py
│
├── utils/               # Utilities and Base Page
│   └── base_page.py
│
├── screenshots/         # Failed test captures (auto-generated)
├── conftest.py          # Pytest fixtures and hooks
├── pytest.ini           # Pytest configuration
├── requirements.txt     # Project dependencies
└── README.md
```

## 🛠️ Setup & Execution

### 1. Prerequisites
- Python 3.11+
- Google Chrome installed

### 2. Install Dependencies
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Run Tests
```bash
# Run all tests
pytest

# Run tests and generate HTML report (already configured in pytest.ini)
pytest --html=report.html --self-contained-html
```

## 📊 Test Scenarios
- **Positive Login:** Verify valid user access to the inventory.
- **Negative Login:** Verify error handling for locked-out users.
- **End-to-End Checkout:** Automate adding items to cart, entering shipping info, and finishing a purchase.
- **Data-Driven Login:** Testing multiple user credentials efficiently.

## 💼 Resume Entry
**Selenium UI Automation Framework for E-commerce Workflow**
- Built a Python-based Selenium automation mini-framework using pytest and Page Object Model to test login, cart, and checkout workflows.
- Implemented reusable page classes, explicit waits, assertions, and HTML reports to improve test maintainability and debugging.
- Added positive and negative test cases with screenshot capture for failed runs, demonstrating software quality and UI testing practices.
