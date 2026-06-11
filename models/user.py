"""User model: represents a person using the system."""
from dataclasses import dataclass, field
from typing import List, Optional
import itertools
import json
from pathlib import Path

from .base import BaseModel


class Person:
    def __init__(self, name: str, email: Optional[str] = None):
        self.name = name
        self.email = email


_id_counter = itertools.count(1)


@dataclass
class User(BaseModel, Person):
    id: int
    name: str
    email: Optional[str] = None
    projects: List[int] = field(default_factory=list)

    def __repr__(self):
        return f"User(id={self.id}, name={self.name})"

    @classmethod
    def create(cls, name: str, email: Optional[str] = None):
        return cls(id=next(_id_counter), name=name, email=email)

    def to_dict(self):
        return {"id": self.id, "name": self.name, "email": self.email, "projects": self.projects}

    @classmethod
    def from_dict(cls, d):
        return cls(id=d["id"], name=d["name"], email=d.get("email"), projects=d.get("projects", []))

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
        users = [cls.from_dict(d) for d in data]
        # keep counter consistent
        if users:
            last = max(u.id for u in users)
            global _id_counter
            _id_counter = itertools.count(last + 1)
        return users

    @classmethod
    def save_all(cls, users, path: str):
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("w") as fh:
            json.dump([u.to_dict() for u in users], fh, indent=2)
