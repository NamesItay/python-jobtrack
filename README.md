# JobTrack — Python CLI Job Application Tracker

JobTrack is a small command-line application for tracking job applications.  
It is designed as a clean portfolio project: simple enough to explain, but structured like a real Python project.

## What the project does

The app lets you:

- Add a job application
- List all applications
- Filter applications by status
- Update an application's status
- Search by company or role
- Show statistics by status
- Export the data to CSV

The data is saved locally in a SQLite database under `data/jobtrack.db`.

## Why this is a good project to show an employer

This project demonstrates:

- Python project structure using `src/`
- CLI development with `argparse`
- SQLite persistence with `sqlite3`
- Data validation using a `dataclass`
- Separation of concerns:
  - `cli.py` handles user commands
  - `service.py` handles business logic
  - `database.py` handles SQLite setup
  - `models.py` defines the data model
  - `utils.py` contains helper functions
- Unit tests with `unittest`
- CSV export
- Error handling and input validation
- No external dependencies

## Folder structure

```text
python-jobtrack/
├── Makefile
├── README.md
├── pyproject.toml
├── data/
│   └── .gitkeep
├── src/
│   └── jobtrack/
│       ├── __init__.py
│       ├── cli.py
│       ├── database.py
│       ├── models.py
│       ├── service.py
│       └── utils.py
└── tests/
    └── test_service.py
```

## How to run

From the project root:

```bash
make test
```

Run a demo:

```bash
make demo
```

Or run commands manually:

```bash
PYTHONPATH=src python3 -m jobtrack.cli add --company Google --role "Software Intern" --status APPLIED --date 2026-07-08
PYTHONPATH=src python3 -m jobtrack.cli list
PYTHONPATH=src python3 -m jobtrack.cli update-status 1 INTERVIEW
PYTHONPATH=src python3 -m jobtrack.cli search Google
PYTHONPATH=src python3 -m jobtrack.cli stats
PYTHONPATH=src python3 -m jobtrack.cli export data/applications.csv
```

## Main commands

### Add application

```bash
PYTHONPATH=src python3 -m jobtrack.cli add \
  --company Google \
  --role "Software Intern" \
  --status APPLIED \
  --date 2026-07-08 \
  --link "https://careers.google.com" \
  --notes "Applied through careers page"
```

### List applications

```bash
PYTHONPATH=src python3 -m jobtrack.cli list
```

### List only interviews

```bash
PYTHONPATH=src python3 -m jobtrack.cli list --status INTERVIEW
```

### Update status

```bash
PYTHONPATH=src python3 -m jobtrack.cli update-status 1 INTERVIEW
```

### Search

```bash
PYTHONPATH=src python3 -m jobtrack.cli search backend
```

### Statistics

```bash
PYTHONPATH=src python3 -m jobtrack.cli stats
```

### Export to CSV

```bash
PYTHONPATH=src python3 -m jobtrack.cli export data/applications.csv
```

## Valid statuses

```text
INTERESTED
APPLIED
INTERVIEW
OFFER
REJECTED
```

## How the code works

### `models.py`

Defines the `Application` dataclass.  
The `Application.create()` method validates the input before the app stores it.

It checks:

- Company is not empty
- Role is not empty
- Status is valid
- Date is in `YYYY-MM-DD` format

### `database.py`

Responsible for connecting to SQLite and creating the table if needed.

The table is created only once:

```sql
CREATE TABLE IF NOT EXISTS applications (...)
```

This means the app can run even if the database file does not exist yet.

### `service.py`

Contains the business logic:

- Add application
- List applications
- Update status
- Search
- Generate statistics
- Export CSV

This file does not know anything about command-line arguments.  
That makes it easy to test.

### `cli.py`

Uses `argparse` to convert terminal commands into function calls.

For example:

```bash
jobtrack add --company Google --role "Software Intern"
```

is translated into:

```python
Application.create(...)
add_application(...)
```

### `tests/test_service.py`

Uses Python's built-in `unittest` module.  
Each test uses a temporary database, so tests do not affect real data.

## Interview explanation

You can explain the project like this:

> I built a command-line job application tracker in Python. The project uses a clean `src/` structure and separates the CLI layer from the business logic and database layer. The app stores data in SQLite, validates user input with a dataclass, supports searching, status updates, statistics, and CSV export. I also added unit tests that run against a temporary database, so the core logic can be tested safely without touching real user data.

## Possible improvements

Good follow-up ideas if an interviewer asks how you would improve it:

- Add a web interface with Flask or FastAPI
- Add deadlines and reminders
- Add pagination for large result sets
- Add update/delete commands
- Add JSON export
- Add GitHub Actions CI to run tests automatically
- Add type checking with `mypy`
