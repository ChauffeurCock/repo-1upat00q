"""Tests for the NotificationService."""

import pytest

from src.services.notification_service import (
    NotificationPriority,
    NotificationService,
    NotificationType,
)


class TestNotificationService:
    def _make_service(self):
        return NotificationService()

    def test_initial_state(self):
        svc = self._make_service()
        assert svc.total_notifications == 0
        assert svc.sent_count == 0
        assert svc.failed_count == 0

    def test_send_notification(self):
        svc = self._make_service()
        n = svc.send_notification("user@test.com", "Hello", "Body text")
        assert n.recipient == "user@test.com"
        assert n.subject == "Hello"
        assert n.body == "Body text"
        assert n.sent_at is not None
        assert svc.total_notifications == 1
        assert svc.sent_count == 1

    def test_send_notification_with_type_and_priority(self):
        svc = self._make_service()
        n = svc.send_notification(
            "user@test.com",
            "Alert",
            "Urgent message",
            notification_type=NotificationType.SMS,
            priority=NotificationPriority.URGENT,
        )
        assert n.notification_type == NotificationType.SMS
        assert n.priority == NotificationPriority.URGENT

    def test_send_empty_recipient_raises(self):
        svc = self._make_service()
        with pytest.raises(ValueError, match="Recipient cannot be empty"):
            svc.send_notification("", "Subject", "Body")

    def test_send_empty_body_raises(self):
        svc = self._make_service()
        with pytest.raises(ValueError, match="body cannot be empty"):
            svc.send_notification("user@test.com", "Subject", "")

    def test_get_notifications_for_recipient(self):
        svc = self._make_service()
        svc.send_notification("a@test.com", "S1", "B1")
        svc.send_notification("b@test.com", "S2", "B2")
        svc.send_notification("a@test.com", "S3", "B3")
        results = svc.get_notifications_for_recipient("a@test.com")
        assert len(results) == 2

    def test_get_unread_notifications(self):
        svc = self._make_service()
        svc.send_notification("a@test.com", "S1", "B1")
        svc.send_notification("a@test.com", "S2", "B2")
        svc.mark_as_read("a@test.com", "S1")
        unread = svc.get_unread_notifications("a@test.com")
        assert len(unread) == 1
        assert unread[0].subject == "S2"

    def test_mark_as_read_success(self):
        svc = self._make_service()
        svc.send_notification("a@test.com", "S1", "B1")
        assert svc.mark_as_read("a@test.com", "S1") is True

    def test_mark_as_read_not_found(self):
        svc = self._make_service()
        assert svc.mark_as_read("nobody@test.com", "S1") is False

    def test_get_notifications_by_priority(self):
        svc = self._make_service()
        svc.send_notification(
            "a@test.com", "S1", "B1", priority=NotificationPriority.HIGH
        )
        svc.send_notification(
            "a@test.com", "S2", "B2", priority=NotificationPriority.LOW
        )
        results = svc.get_notifications_by_priority(NotificationPriority.HIGH)
        assert len(results) == 1
        assert results[0].subject == "S1"

    def test_get_notifications_by_type(self):
        svc = self._make_service()
        svc.send_notification(
            "a@test.com", "S1", "B1", notification_type=NotificationType.PUSH
        )
        svc.send_notification(
            "a@test.com", "S2", "B2", notification_type=NotificationType.EMAIL
        )
        results = svc.get_notifications_by_type(NotificationType.PUSH)
        assert len(results) == 1

    def test_clear_notifications(self):
        svc = self._make_service()
        svc.send_notification("a@test.com", "S1", "B1")
        svc.send_notification("a@test.com", "S2", "B2")
        svc.send_notification("b@test.com", "S3", "B3")
        cleared = svc.clear_notifications("a@test.com")
        assert cleared == 2
        assert svc.total_notifications == 1
