from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Note:
    id: int
    title: str
    body: str
    created: datetime
    tags: list[str] = field(default_factory=list)
