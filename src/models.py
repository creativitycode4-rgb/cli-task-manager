# src/models.py
from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal


@dataclass
class Task:
    id: int
    title: str
    description: str = ''
    priority: Literal['high', 'medium', 'low'] = 'medium'
    status: Literal['pending', 'done'] = 'pending'
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority,
            'status': self.status,
            'created_at': self.created_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Task':
        return cls(**data)