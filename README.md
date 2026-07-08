# JobTrack — Python CLI Job Application Tracker

JobTrack is a command-line application for tracking job applications.

It allows users to add job applications, update their status, search existing applications, view statistics, and export data to CSV.

The project uses a modular Python structure with separate layers for the CLI, business logic, data model, and SQLite database access.

---

## Features

- Add new job applications
- List all saved applications
- Update application status
- Search applications by company, role, or status
- View statistics by application status
- Export applications to a CSV file
- Store data locally using SQLite
- Run unit tests with `unittest`

---

## Project Structure

```text
python-jobtrack/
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
├── tests/
│   └── test_service.py
├── Makefile
├── README.md
├── pyproject.toml
└── .gitignore
```

---

## Installation

This project uses only Python standard-library modules.

No external dependencies are required.

Recommended Python version:

```bash
python3 --version
```

---

## Run Tests

```bash
make test
```

This runs the unit tests located in the `tests/` directory.

---

## Run Demo

```bash
make demo
```

The demo adds sample job applications, lists them, and prints status statistics.

---

## Usage

All commands should be run from the project root:

```bash
PYTHONPATH=src python3 -m jobtrack.cli
```

### Add an application

```bash
PYTHONPATH=src python3 -m jobtrack.cli add \
  --company Google \
  --role "Software Intern" \
  --status APPLIED \
  --date 2026-07-08 \
  --notes "Applied through careers page"
```

### List applications

```bash
PYTHONPATH=src python3 -m jobtrack.cli list
```

### Update application status

```bash
PYTHONPATH=src python3 -m jobtrack.cli update-status 1 INTERVIEW
```

### Search applications

```bash
PYTHONPATH=src python3 -m jobtrack.cli search Google
```

### Show statistics

```bash
PYTHONPATH=src python3 -m jobtrack.cli stats
```

### Export to CSV

```bash
PYTHONPATH=src python3 -m jobtrack.cli export data/applications.csv
```

---

## Application Statuses

Supported statuses:

```text
APPLIED
INTERVIEW
OFFER
REJECTED
WITHDRAWN
```

---

## Technical Details

The project is divided into clear modules:

- `cli.py` handles command-line arguments and user interaction
- `models.py` defines the job application data structure
- `database.py` handles SQLite database operations
- `service.py` contains the main application logic
- `utils.py` contains helper functions
- `test_service.py` tests the business logic

SQLite is used for local persistence.  
The database file is created automatically inside the `data/` directory when the application runs.

---

## Technologies

- Python 3
- SQLite
- `argparse`
- `dataclasses`
- `unittest`
- Makefile
