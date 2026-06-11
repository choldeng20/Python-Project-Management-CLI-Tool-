"""Project model: tracks projects and their tasks."""
from dataclasses import dataclass, field
from typing import List, Optional
import itertools
import json
from pathlib import Path

from .base import BaseModel


_proj_counter = itertools.count(1)


@dataclass
class Project(BaseModel):
    id: int
    title: str
    description: Optional[str] = ""
    due_date: Optional[str] = None
    owner_id: Optional[int] = None
    tasks: List[int] = field(default_factory=list)

    def __repr__(self):
        return f"Project(id={self.id}, title={self.title})"

    @classmethod
    def create(cls, title, description="", due_date=None, owner_id=None):
        return cls(id=next(_proj_counter), title=title, description=description, due_date=(due_date.isoformat() if hasattr(due_date, "isoformat") else due_date), owner_id=owner_id)

    def to_dict(self):
        return {"id": self.id, "title": self.title, "description": self.description, "due_date": self.due_date, "owner_id": self.owner_id, "tasks": self.tasks}

    @classmethod
    def from_dict(cls, d):
        return cls(id=d["id"], title=d["title"], description=d.get("description", ""), due_date=d.get("due_date"), owner_id=d.get("owner_id"), tasks=d.get("tasks", []))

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
        projs = [cls.from_dict(d) for d in data]
        if projs:
            last = max(pj.id for pj in projs)
            global _proj_counter
            _proj_counter = itertools.count(last + 1)
        return projs

    @classmethod
    def save_all(cls, projs, path: str):
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("w") as fh:
            json.dump([pj.to_dict() for pj in projs], fh, indent=2)
