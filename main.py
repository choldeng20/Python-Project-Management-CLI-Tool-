#!/usr/bin/env python3
"""CLI entrypoint for the Project Management Tool."""
import argparse
import os
from rich import print
from rich.table import Table

from models import User, Project, Task
from utils.helpers import parse_date, format_date

BASE_DIR = os.environ.get("PM_DATA_DIR", ".")
DATA_FILES = {
    "users": os.path.join(BASE_DIR, "data", "users.json"),
    "projects": os.path.join(BASE_DIR, "data", "projects.json"),
    "tasks": os.path.join(BASE_DIR, "data", "tasks.json"),
}


def cmd_add_user(args):
    users = User.load_all(DATA_FILES["users"])
    user = User.create(args.name, args.email)
    users.append(user)
    User.save_all(users, DATA_FILES["users"])
    print(f"[green]User created:[/green] {user}")


def cmd_list_users(args):
    users = User.load_all(DATA_FILES["users"])
    table = Table(title="Users")
    table.add_column("ID")
    table.add_column("Name")
    table.add_column("Email")
    for u in users:
        table.add_row(str(u.id), u.name, u.email or "")
    print(table)


def cmd_add_project(args):
    users = User.load_all(DATA_FILES["users"])
    projects = Project.load_all(DATA_FILES["projects"])
    user = next((u for u in users if u.name == args.user or str(u.id) == args.user), None)
    if not user:
        print(f"[red]User not found:[/red] {args.user}")
        return
    due = parse_date(args.due_date) if args.due_date else None
    proj = Project.create(args.title, args.description or "", due, owner_id=user.id)
    projects.append(proj)
    Project.save_all(projects, DATA_FILES["projects"])
    # Link project to user
    user.projects.append(proj.id)
    User.save_all(users, DATA_FILES["users"])
    print(f"[green]Project created:[/green] {proj}")


def cmd_list_projects(args):
    projects = Project.load_all(DATA_FILES["projects"])
    users = User.load_all(DATA_FILES["users"])
    table = Table(title="Projects")
    table.add_column("ID")
    table.add_column("Title")
    table.add_column("Owner")
    table.add_column("Due")
    for p in projects:
        owner = next((u.name for u in users if u.id == p.owner_id), "(unknown)")
        table.add_row(str(p.id), p.title, owner, format_date(p.due_date) or "")
    print(table)


def cmd_add_task(args):
    projects = Project.load_all(DATA_FILES["projects"])
    tasks = Task.load_all(DATA_FILES["tasks"])
    users = User.load_all(DATA_FILES["users"])
    project = next((p for p in projects if p.title == args.project or str(p.id) == args.project), None)
    if not project:
        print(f"[red]Project not found:[/red] {args.project}")
        return
    assignee = None
    if args.assigned_to:
        assignee = next((u for u in users if u.name == args.assigned_to or str(u.id) == args.assigned_to), None)
        if not assignee:
            print(f"[red]Assignee not found:[/red] {args.assigned_to}")
            return
    contributors_ids = []
    if getattr(args, "contributors", None):
        parts = [p.strip() for p in args.contributors.split(",") if p.strip()]
        for part in parts:
            u = next((u for u in users if u.name == part or str(u.id) == part), None)
            if u:
                contributors_ids.append(u.id)
            else:
                print(f"[yellow]Warning: contributor not found:[/yellow] {part}")
    task = Task.create(args.title, project_id=project.id, assigned_to=(assignee.id if assignee else None), contributors=contributors_ids)
    tasks.append(task)
    Task.save_all(tasks, DATA_FILES["tasks"])
    # Link task to project
    project.tasks.append(task.id)
    projects = Project.load_all(DATA_FILES["projects"])
    # update existing project entry
    for i, pj in enumerate(projects):
        if pj.id == project.id:
            projects[i] = project
            break
    else:
        projects.append(project)
    Project.save_all(projects, DATA_FILES["projects"])
    print(f"[green]Task created:[/green] {task}")


def cmd_list_tasks(args):
    tasks = Task.load_all(DATA_FILES["tasks"])
    projects = Project.load_all(DATA_FILES["projects"])
    users = User.load_all(DATA_FILES["users"])
    table = Table(title="Tasks")
    table.add_column("ID")
    table.add_column("Title")
    table.add_column("Project")
    table.add_column("Status")
    table.add_column("Assigned To")
    for t in tasks:
        proj = next((p.title for p in projects if p.id == t.project_id), "(none)")
        assignee = next((u.name for u in users if u.id == t.assigned_to), "")
        table.add_row(str(t.id), t.title, proj, t.status, assignee)
    print(table)


def cmd_complete_task(args):
    tasks = Task.load_all(DATA_FILES["tasks"])
    task = next((t for t in tasks if str(t.id) == args.task or t.title == args.task), None)
    if not task:
        print(f"[red]Task not found:[/red] {args.task}")
        return
    task.mark_complete()
    Task.save_all(tasks, DATA_FILES["tasks"])
    print(f"[green]Task completed:[/green] {task}")


def cmd_search_projects(args):
    projects = Project.load_all(DATA_FILES["projects"])
    users = User.load_all(DATA_FILES["users"])
    matches = projects
    if args.user:
        user = next((u for u in users if u.name == args.user or str(u.id) == args.user), None)
        if not user:
            print(f"[red]User not found:[/red] {args.user}")
            return
        matches = [p for p in projects if p.owner_id == user.id]
    table = Table(title=f"Projects (matched: {len(matches)})")
    table.add_column("ID")
    table.add_column("Title")
    table.add_column("Owner")
    for p in matches:
        owner = next((u.name for u in users if u.id == p.owner_id), "(unknown)")
        table.add_row(str(p.id), p.title, owner)
    print(table)


def build_parser():
    parser = argparse.ArgumentParser(description="Project Management CLI")
    sub = parser.add_subparsers(dest="cmd")

    a = sub.add_parser("add-user")
    a.add_argument("--name", required=True)
    a.add_argument("--email", required=False)
    a.set_defaults(func=cmd_add_user)

    sub.add_parser("list-users").set_defaults(func=cmd_list_users)

    p = sub.add_parser("add-project")
    p.add_argument("--user", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--description", required=False)
    p.add_argument("--due-date", required=False)
    p.set_defaults(func=cmd_add_project)

    sub.add_parser("list-projects").set_defaults(func=cmd_list_projects)

    t = sub.add_parser("add-task")
    t.add_argument("--project", required=True)
    t.add_argument("--title", required=True)
    t.add_argument("--assigned-to", required=False)
    t.add_argument("--contributors", required=False, help="Comma-separated list of user names or ids")
    t.set_defaults(func=cmd_add_task)

    sub.add_parser("list-tasks").set_defaults(func=cmd_list_tasks)

    c = sub.add_parser("complete-task")
    c.add_argument("--task", required=True)
    c.set_defaults(func=cmd_complete_task)

    s = sub.add_parser("search-projects")
    s.add_argument("--user", required=False)
    s.set_defaults(func=cmd_search_projects)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    if not hasattr(args, "func"):
        parser.print_help()
        return
    args.func(args)


if __name__ == "__main__":
    main()
