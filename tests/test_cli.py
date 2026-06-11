import json
import argparse
from types import SimpleNamespace
from pathlib import Path

import main
from models.user import User


def make_paths(tmp_path):
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    users = data_dir / "users.json"
    projects = data_dir / "projects.json"
    tasks = data_dir / "tasks.json"
    users.write_text("[]")
    projects.write_text("[]")
    tasks.write_text("[]")
    return {"users": str(users), "projects": str(projects), "tasks": str(tasks)}


def test_cli_add_user_project_task(tmp_path, capsys):
    paths = make_paths(tmp_path)
    main.DATA_FILES = paths

    # Add user
    args = SimpleNamespace(name="Alice", email="a@example.com")
    main.cmd_add_user(args)
    users = json.loads(Path(paths["users"]).read_text())
    assert users[0]["name"] == "Alice"

    # Add project for Alice
    args = SimpleNamespace(user="Alice", title="ProjX", description="desc", due_date=None)
    main.cmd_add_project(args)
    projects = json.loads(Path(paths["projects"]).read_text())
    assert projects[0]["title"] == "ProjX"

    # Add another user and assign as contributor
    args = SimpleNamespace(name="Bob", email="b@example.com")
    main.cmd_add_user(args)

    # Add task with contributor Bob
    args = SimpleNamespace(project="ProjX", title="DoIt", assigned_to=None, contributors="Bob")
    main.cmd_add_task(args)
    tasks = json.loads(Path(paths["tasks"]).read_text())
    assert tasks[0]["title"] == "DoIt"
    assert isinstance(tasks[0].get("contributors", []), list)
