# Project Management CLI Tool

Simple command-line app to manage users, projects, and tasks.

Setup

1. Create a virtualenv and install requirements:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Usage

- Add user: `python main.py add-user --name "Alex" --email alex@example.com`
- List users: `python main.py list-users`
- Add project: `python main.py add-project --user "Alex" --title "CLI Tool" --due-date 2026-12-31`
- Add task: `python main.py add-task --project "CLI Tool" --title "Implement add-task" --assigned-to "Alex"`

Data is persisted as JSON in `data/`.

Tests

Run tests with `pytest`.
