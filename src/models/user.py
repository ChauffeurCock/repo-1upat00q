"""User model."""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class User:
    """Represents a user in the system."""

    username: str
    email: str
    first_name: str = ""
    last_name: str = ""
    is_active: bool = True
    created_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """Validate user data after initialization."""
        if not self.username or not self.username.strip():
            raise ValueError("Username cannot be empty")
        if not self.email or not self.email.strip():
            raise ValueError("Email cannot be empty")
        if "@" not in self.email or "." not in self.email.split("@")[-1]:
            raise ValueError(f"Invalid email format: {self.email}")

    @property
    def full_name(self) -> str:
        """Get the user's full name."""
        parts = [self.first_name, self.last_name]
        return " ".join(p for p in parts if p)

    @property
    def display_name(self) -> str:
        """Get display name (full name if available, otherwise username)."""
        return self.full_name or self.username

    def deactivate(self) -> None:
        """Deactivate the user account."""
        self.is_active = False

    def activate(self) -> None:
        """Activate the user account."""
        self.is_active = True

    def update_email(self, new_email: str) -> None:
        """Update the user's email address.

        Raises:
            ValueError: If the email format is invalid.
        """
        if "@" not in new_email or "." not in new_email.split("@")[-1]:
            raise ValueError(f"Invalid email format: {new_email}")
        self.email = new_email

    def to_dict(self) -> dict:
        """Convert user to a dictionary representation."""
        return {
            "username": self.username,
            "email": self.email,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "is_active": self.is_active,
            "full_name": self.full_name,
            "created_at": self.created_at.isoformat(),
        }
