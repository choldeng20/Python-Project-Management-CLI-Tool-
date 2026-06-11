"""Task model: represents tasks under projects."""
from dataclasses import dataclass, field
from typing import Optional, List
import itertools
import json
from pathlib import Path

from .base import BaseModel


_task_counter = itertools.count(1)


@dataclass
class Task(BaseModel):
    id: int
    title: str
    status: str = "open"
    project_id: Optional[int] = None
    assigned_to: Optional[int] = None
    contributors: List[int] = field(default_factory=list)

    def __repr__(self):
        return f"Task(id={self.id}, title={self.title}, status={self.status})"

    @classmethod
    def create(cls, title, project_id=None, assigned_to=None, contributors=None):
        return cls(id=next(_task_counter), title=title, status="open", project_id=project_id, assigned_to=assigned_to, contributors=(contributors or []))

    def mark_complete(self):
        self.status = "done"

    def to_dict(self):
        return {"id": self.id, "title": self.title, "status": self.status, "project_id": self.project_id, "assigned_to": self.assigned_to, "contributors": self.contributors}

    @classmethod
    def from_dict(cls, d):
        return cls(id=d["id"], title=d["title"], status=d.get("status", "open"), project_id=d.get("project_id"), assigned_to=d.get("assigned_to"), contributors=d.get("contributors", []))

    @classmethod
    def load_all(cls, path: str):
        p = Path(path)
        if not p.exists():
            return []
        try:
            with p.open() as fh:
                data = json.load(fh)
        except Exception:
            return []
        tasks = [cls.from_dict(d) for d in data]
        if tasks:
            last = max(t.id for t in tasks)
            global _task_counter
            _task_counter = itertools.count(last + 1)
        return tasks

    @classmethod
    def save_all(cls, tasks, path: str):
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("w") as fh:
            json.dump([t.to_dict() for t in tasks], fh, indent=2)
