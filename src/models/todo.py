"""Todo data model for Phase I console application."""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Todo:
    """Represents a todo item with all necessary attributes.

    Attributes:
        id: Unique identifier (auto-generated sequential integer)
        title: Task title (required, non-empty string)
        description: Optional task details (defaults to empty string)
        status: Current state - "pending" or "complete" (defaults to "pending")
        created_at: Timestamp when todo was created (auto-generated)
    """
    id: int
    title: str
    description: str = ""
    status: str = "pending"
    created_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        """Validate todo attributes after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Title cannot be empty")
        if self.status not in ("pending", "complete"):
            raise ValueError("Status must be 'pending' or 'complete'")
