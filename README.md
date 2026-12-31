# FoundIt | Lost and Found Test Automation

[![FoundIt regression tests](https://github.com/olenanovosad/foundit-test-automation/actions/workflows/regression.yaml/badge.svg?branch=main)](https://github.com/olenanovosad/foundit-test-automation/actions/workflows/regression.yaml)

[Live Demo](https://acit-2911-project-1.onrender.com/)

I built a Python test framework for FoundIt, a campus lost and found application my team developed at BCIT. The suite checks whether administrators can sign in, find items and save new records. It also checks that unauthenticated requests cannot read the admin catalog.

**20 regression cases** · 15 browser tests with Selenium · 5 API tests with HTTPX

## Start with one end-to-end test

[Add an item](automation/tests/ui/test_add_item.py) follows a record from the browser to SQLite. A pytest fixture signs in and opens the catalog. The test creates an item with a unique name, searches for it and checks that exactly one result matches. It then verifies the saved name, category, campus and status directly in SQLite. Fixture cleanup removes the test item even if an assertion fails.

Checking both layers catches mistakes such as a correct item name appearing in the catalog while the application saves the wrong campus.

## Coverage

| Area | Cases | What the tests check |
| --- | ---: | --- |
| [Homepage](automation/tests/ui/test_smoke.py) and [login](automation/tests/ui/test_login.py) | 5 | Page title, administrator access and three incorrect passwords |
| [Catalog](automation/tests/ui/test_catalog.py) | 9 | Full and partial names, case variations, empty results and four category filters |
| [Item creation](automation/tests/ui/test_add_item.py) | 1 | Catalog result and stored database values |
| [API authentication](automation/tests/api/test_auth_api.py) | 2 | Successful login and rejected credentials |
| [Catalog API](automation/tests/api/test_catalog_api.py) | 3 | Unauthorized access, authenticated results with pagination and category filtering |

## How the framework works

- [Page objects](automation/pages/) keep locators and browser actions together. When a search refreshes the table, Selenium waits for the previous row to leave the page before reading results.
- [Shared pytest fixtures](automation/tests/conftest.py) manage Chrome sessions, authenticated HTTPX clients and test data cleanup.
- [Database scripts](automation/scripts/) prepare a dedicated SQLite database. Seven seeded records include five active items, one claimed item and one deleted item. The default catalog should show only the five active items.

## Run locally with PowerShell

Use Python 3.14, Node.js 24 and Google Chrome. Start in the repository root with a fresh checkout.

### 1. Install dependencies

```powershell
Set-Location application
npm.cmd ci
Set-Location ../automation
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 2. Prepare the test database

Create a local `automation/.env` file. Replace the password placeholder with a test-only password before initialization. Keep this file out of Git.

```dotenv
BASE_URL=http://localhost:5000
ADMIN_USERNAME=test_admin
ADMIN_PASSWORD=replace-with-a-test-only-password
HEADLESS=false
```

**Seeding deletes all existing rows in the test database's items table.** Use only the dedicated local `application/foundit-test.db`. Initialization skips an existing database, so changing the password in the environment will not update an existing administrator.

From `automation`, run:

```powershell
.\.venv\Scripts\python.exe -m scripts.init_database
.\.venv\Scripts\python.exe -m scripts.seed_database
```

### 3. Start the application

In the same terminal, run the server and leave it running.

```powershell
Set-Location ../application
$env:DB_FILE = "foundit-test.db"
node app.js
```

### 4. Run the suite

Open a second PowerShell terminal at the repository root.

```powershell
Set-Location automation
.\.venv\Scripts\python.exe -m pytest -v -m regression --html=reports/report.html --self-contained-html
Start-Process reports/report.html
```

For a quick check, replace `-m regression` with `-m smoke`. To run only API tests, use `tests/api` in place of `-m regression`.

## Continuous integration

The [GitHub Actions workflow](.github/workflows/regression.yaml) runs on pushes to main, pull requests targeting main and manual runs. It prepares an Ubuntu runner, generates temporary credentials, initializes the database and starts the Node.js application. Once the server responds, pytest runs the suite with Chrome in headless mode.

The workflow uploads the HTML report and any failure screenshots as **regression-results** for seven days. For a browser assertion failure, open the failed case in the report to see the screenshot captured before Chrome closed.

## Credits

**Olena Novosad** — Designed and implemented the Python test automation
framework, UI and API tests, database validation and GitHub Actions CI pipeline.

**BCIT FoundIt Team** — Developed the original Lost and Found web
application as part of an academic team project at BCIT.

- [Original BCIT team repository](https://github.com/pauldidenko/ACIT_2911_Project)
- [Application under test](application/)