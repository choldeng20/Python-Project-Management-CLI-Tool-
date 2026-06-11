# Project Management CLI Tool

Lightweight command-line application to manage users, projects, and tasks for small teams.

Features

- Create and list users (`add-user`, `list-users`)
- Create and list projects (`add-project`, `list-projects`)
- Create and list tasks (`add-task`, `list-tasks`)
- Assign tasks to users and add multiple contributors to a task
- Persist data to local JSON files (configurable via environment variable)
- Unit and integration tests included; CI workflow provided

Quickstart

1. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run CLI commands (examples):

```bash
# Add a user
python main.py add-user --name "Alex" --email alex@example.com

# List users
python main.py list-users

# Add a project for user 'Alex'
python main.py add-project --user "Alex" --title "CLI Tool" --description "Tooling" --due-date 2026-12-31

# Add a task and include contributors (comma-separated names or ids)
python main.py add-task --project "CLI Tool" --title "Implement add-task" --assigned-to "Alex" --contributors "Bob,3"

# List projects and tasks
python main.py list-projects
python main.py list-tasks
```

Data storage

- By default JSON files are stored under `./data/`:
	- `data/users.json`
	- `data/projects.json`
	- `data/tasks.json`
- To change where data is stored, set the `PM_DATA_DIR` environment variable to the project directory you want used for storing `data/`.

Development and tests

- Run the full test suite:

```bash
PYTHONPATH='.' pytest -q tests
```

- End-to-end tests use the `PM_DATA_DIR` env var so they don't interfere with your local data directory.

Packaging and CI

- A minimal `pyproject.toml` is included to allow packaging.
- GitHub Actions workflow is included at `.github/workflows/ci.yml` to run tests on push and PRs.

Project layout

- `main.py` — CLI entrypoint and command handlers
- `models/` — `User`, `Project`, `Task` model classes
- `utils/` — helper utilities (date parsing, formatting)
- `data/` — default JSON storage (created automatically)
- `tests/` — unit and integration tests
- `requirements.txt` — Python dependencies

Contributing

- Create issues or PRs on the repository. This project includes tests; please add tests for new behavior.

License

This repository does not include a license file. Add a `LICENSE` file to indicate terms for reuse.
