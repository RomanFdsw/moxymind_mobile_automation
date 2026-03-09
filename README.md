# Moxymind Mobile Test Automation Task

This repository contains a simple mobile test automation framework built for **iOS** using **Python, Appium and Pytest**.

The framework demonstrates basic mobile test automation architecture using **Page Object Model** and can be executed from the command line on an **iOS Simulator**.

---

# System Under Test

iOS **Settings** application.

---

# Technology Stack

- Python
- Pytest
- Appium
- Selenium WebDriver
- iOS Simulator
- Allure Reporting
- Page Object Model (POM)

---

# Framework Design

The framework is structured into several layers:

### pages
Contains **Page Objects** representing application screens.

### tests
Contains **test scenarios** that validate application behaviour.

### utils
Contains helper modules such as **driver initialization**.

### conftest.py
Defines **pytest fixtures** for driver lifecycle management.

---

# Implemented Test Scenarios

The following automated scenarios are implemented:

### Test 1
Open **General** settings section and verify that the page is opened.

### Test 2
Open **Accessibility** settings section and verify that the page is opened.

### Test 3
Open **Privacy & Security** settings section and verify that the page is opened.

---

# Project Structure

```
moxymind_test_task
├── pages
│   └── settings_page.py
├── tests
│   └── test_settings.py
├── utils
│   └── driver_factory.py
├── conftest.py
├── requirements.txt
├── package.json
├── package-lock.json
├── README.md
└── .gitignore
```

---

# Prerequisites

Make sure the following tools are installed:

- Python 3
- Node.js
- Xcode
- iOS Simulator
- Appium
- Homebrew (for installing Allure)

---

# Installation

Create virtual environment:

```bash
python3 -m venv venv
```

Activate virtual environment:

```bash
source venv/bin/activate
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

Install Node dependencies:

```bash
npm install
```

---

# Running Tests

Start Appium server:

```bash
npx appium
```

Run tests:

```bash
pytest -v
```

Expected output:

```
3 passed
```

---

# Allure Reporting

The framework supports **Allure reporting**.

Run tests with Allure results generation:

```bash
pytest -v --alluredir=allure-results
```

Generate and open the report:

```bash
allure serve allure-results
```

Alternatively generate static report:

```bash
allure generate allure-results -o allure-report
```

---

# Notes

- The framework was validated on **iOS Simulator**
- Real device configuration was explored but simulator execution is the primary supported path
- Tests can be executed entirely **from the command line**

---

# Author

Roman Fedusiv