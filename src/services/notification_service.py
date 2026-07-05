"""Notification service for sending alerts and messages."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class NotificationType(Enum):
    """Types of notifications."""

    EMAIL = "email"
    SMS = "sms"
    PUSH = "push"


class NotificationPriority(Enum):
    """Notification priority levels."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


@dataclass
class Notification:
    """Represents a notification."""

    recipient: str
    subject: str
    body: str
    notification_type: NotificationType
    priority: NotificationPriority = NotificationPriority.MEDIUM
    sent_at: datetime | None = None
    is_read: bool = False


class NotificationService:
    """Service for managing and sending notifications."""

    def __init__(self) -> None:
        """Initialize the notification service."""
        self._notifications: list[Notification] = []
        self._sent_count: int = 0
        self._failed_count: int = 0

    @property
    def total_notifications(self) -> int:
        """Get total number of notifications."""
        return len(self._notifications)

    @property
    def sent_count(self) -> int:
        """Get count of sent notifications."""
        return self._sent_count

    @property
    def failed_count(self) -> int:
        """Get count of failed notifications."""
        return self._failed_count

    def send_notification(
        self,
        recipient: str,
        subject: str,
        body: str,
        notification_type: NotificationType = NotificationType.EMAIL,
        priority: NotificationPriority = NotificationPriority.MEDIUM,
    ) -> Notification:
        """Send a notification.

        Raises:
            ValueError: If recipient, subject, or body is empty.
        """
        if not recipient:
            raise ValueError("Recipient cannot be empty")
        if not subject:
            raise ValueError("Notification subject cannot be empty")
        if not body:
            raise ValueError("Notification body cannot be empty")

        try:
            notification = Notification(
                recipient=recipient,
                subject=subject,
                body=body,
                notification_type=notification_type,
                priority=priority,
                sent_at=datetime.now(),
            )
            self._notifications.append(notification)
            self._sent_count += 1
            return notification
        except Exception:
            self._failed_count += 1
            raise

    def get_notifications_for_recipient(
        self, recipient: str
    ) -> list[Notification]:
        """Get all notifications for a specific recipient."""
        return [n for n in self._notifications if n.recipient == recipient]

    def get_unread_notifications(self, recipient: str) -> list[Notification]:
        """Get unread notifications for a recipient."""
        return [
            n
            for n in self._notifications
            if n.recipient == recipient and not n.is_read
        ]

    def mark_as_read(self, recipient: str, subject: str) -> bool:
        """Mark a notification as read.

        Returns:
            True if a notification was found and marked, False otherwise.
        """
        for notification in self._notifications:
            if (
                notification.recipient == recipient
                and notification.subject == subject
                and not notification.is_read
            ):
                notification.is_read = True
                return True
        return False

    def get_notifications_by_priority(
        self, priority: NotificationPriority
    ) -> list[Notification]:
        """Get all notifications of a specific priority."""
        return [n for n in self._notifications if n.priority == priority]

    def get_notifications_by_type(
        self, notification_type: NotificationType
    ) -> list[Notification]:
        """Get all notifications of a specific type."""
        return [
            n for n in self._notifications if n.notification_type == notification_type
        ]

    def clear_notifications(self, recipient: str) -> int:
        """Clear all notifications for a recipient.

        Returns:
            Number of notifications cleared.
        """
        original_count = len(self._notifications)
        self._notifications = [
            n for n in self._notifications if n.recipient != recipient
        ]
        return original_count - len(self._notifications)
