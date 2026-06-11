import pytest
from models.user import User
from models.project import Project
from models.task import Task


def test_user_to_from_dict():
    u = User.create("Alice", "a@example.com")
    d = u.to_dict()
    u2 = User.from_dict(d)
    assert u2.name == "Alice"
    assert u2.email == "a@example.com"


def test_project_to_from_dict():
    p = Project.create("Proj", "desc", None, owner_id=1)
    d = p.to_dict()
    p2 = Project.from_dict(d)
    assert p2.title == "Proj"
    assert p2.owner_id == 1


def test_task_lifecycle():
    t = Task.create("Task1", project_id=1, assigned_to=1)
    assert t.status == "open"
    t.mark_complete()
    assert t.status == "done"


def test_task_with_contributors():
    t = Task.create("Task2", project_id=1, assigned_to=1, contributors=[2,3])
    d = t.to_dict()
    t2 = Task.from_dict(d)
    assert t2.contributors == [2,3]
