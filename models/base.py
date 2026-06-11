"""Base classes and helpers for models."""
from dataclasses import dataclass


@dataclass
class BaseModel:
    id: int

    def to_dict(self):
        return self.__dict__

    @classmethod
    def from_dict(cls, data: dict):
        return cls(**data)
