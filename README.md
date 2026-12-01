# flaskr-test-automation

[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![pytest](https://img.shields.io/badge/pytest-9.x-0A9EDC?logo=pytest&logoColor=white)](https://docs.pytest.org/)
[![Selenium](https://img.shields.io/badge/selenium-4.x-43B02A?logo=selenium&logoColor=white)](https://www.selenium.dev/)

Automated unit and browser UI test suite for the open-source [Flaskr](https://github.com/pallets/flask/tree/main/examples/tutorial/flaskr) blog web application, built with **pytest**, **Selenium WebDriver**, the **Page Object Model (POM)**, and **GitHub Actions CI**.

---

## Architecture & Design

The repository keeps the target web application (`flaskr/`), reusable browser abstractions (`framework/`), and automated tests (`tests/`) cleanly separated:

```text
flaskr-test-automation/
├── .github/
│   └── workflows/
│       └── ci.yml                 # GitHub Actions CI pipeline (headless Chrome + HTML report)
├── flaskr/                        # Target open-source Flask web application (SUT)
│   ├── __init__.py
│   ├── auth.py
│   ├── blog.py
│   ├── db.py
│   ├── schema.sql
│   ├── static/
│   └── templates/
├── framework/                     # Page Object Model (POM) layer
│   ├── locators/
│   │   ├── auth_locators.py       # Authentication element locators
│   │   └── post_locators.py       # Blog CRUD element locators
│   └── pages/
│       ├── base_page.py           # Explicit wait wrappers (WebDriverWait, alerts, URLs)
│       ├── login_page.py          # Login & session navigation interactions
│       ├── register_page.py       # User registration form interactions
│       └── post_page.py           # Blog feed, create, edit & delete interactions
├── tests/
│   ├── conftest.py                # Isolated temp SQLite DB, ephemeral live server & Chrome fixtures
│   ├── unit/
│   │   ├── test_auth_logic.py     # Unit tests for registration, hashing, login & access checks
│   │   ├── test_blog_logic.py     # Unit tests for blog CRUD workflows & validation
│   │   └── test_db_and_access.py  # Unit tests for SQLite lifecycle & 403 author checks
│   └── ui/
│       ├── test_auth_ui.py        # Auth UI workflow & flash alert assertions
│       └── test_blog_ui.py        # Blog CRUD & multi-user isolation UI tests
├── pytest.ini                     # Test discovery rules & custom markers (unit, ui, smoke)
└── requirements.txt               # Project dependencies
```

### Key Framework Highlights
- **Strict Page Object Model (POM):** Element selectors live in `framework/locators/`, browser actions live in `framework/pages/`, and assertions live strictly inside `tests/`.
- **No Arbitrary Sleeps:** `BasePage` uses Selenium `WebDriverWait` and `expected_conditions` for stable element lookup and alert handling.
- **Per-Test Isolation:** Each test spins up an ephemeral SQLite database in a temporary directory and an in-process Flask server on a dynamically assigned free port (`127.0.0.1:0`), eliminating port collisions and shared state leaks.
- **Headless & Local Browser Support:** Runs Chrome visibly by default for local debugging or headless via `--headless` (enabled automatically in CI).

---

## Test Coverage Summary

| Module | Test Type | Test File | Cases Covered |
| :--- | :--- | :--- | :--- |
| **Authentication** | Unit (`pytest`) | `tests/unit/test_auth_logic.py` | **14** *(valid signup & password hashing, missing fields, duplicate username, length boundaries, login session, invalid credentials, logout, `@login_required`)* |
| **Authentication** | UI (`Selenium`) | `tests/ui/test_auth_ui.py` | **7** *(registration redirect, valid login nav state, duplicate user flash alert, invalid login flash alerts, logout, protected redirect)* |
| **Blog CRUD** | Unit (`pytest`) | `tests/unit/test_blog_logic.py` | **13** *(feed ordering, post create/edit/delete, empty title boundaries, 404 checks, login protection)* |
| **DB & Permissions** | Unit (`pytest`) | `tests/unit/test_db_and_access.py` | **4** *(DB connection reuse/teardown, `init-db` CLI command, 403 cross-user edit/delete protection)* |
| **Blog & Isolation** | UI (`Selenium`) | `tests/ui/test_blog_ui.py` | **5** *(create post on feed, update post, delete post + alert confirm, empty title guard, cross-user Edit visibility)* |

---

## Setup

### 1. Clone and create a virtual environment
```bash
git clone https://github.com/IbadatKhan/flaskr-test-automation.git
cd flaskr-test-automation
python -m venv .venv
```

Activate the virtual environment:
```powershell
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
```
```bash
# macOS / Linux
source .venv/bin/activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the web application manually (optional)
```bash
flask --app flaskr init-db
flask --app flaskr run
```

---

## Running Tests

### Run the full test suite
```bash
# Run with visible Chrome browser
pytest

# Run UI tests in headless Chrome (recommended for CI / quick checks)
pytest --headless
```

### Run specific suites by marker or directory
```bash
# Fast unit tests only
pytest -m unit

# Selenium browser UI tests only (headless)
pytest -m ui --headless

# Critical path smoke suite
pytest -m smoke --headless
```

### Generate a self-contained HTML report
```bash
pytest --headless --html=reports/test_report.html --self-contained-html
```

---

## Continuous Integration

The workflow in `.github/workflows/ci.yml` runs automatically on every **push** and **pull request** targeting `main`:
1. Installs dependencies on `ubuntu-latest` (Python 3.11) and configures Google Chrome.
2. Executes unit tests (`pytest -m unit`).
3. Executes the complete suite in headless mode (`pytest --headless`) and exports `reports/test_report.html` as a downloadable build artifact.
