"""Tests for the User model."""

import pytest

from src.models.user import User


class TestUser:
    def _make_user(self, **kwargs):
        defaults = {
            "username": "jdoe",
            "email": "jdoe@example.com",
            "first_name": "John",
            "last_name": "Doe",
        }
        defaults.update(kwargs)
        return User(**defaults)

    def test_create_user(self):
        u = self._make_user()
        assert u.username == "jdoe"
        assert u.email == "jdoe@example.com"
        assert u.is_active is True

    def test_full_name(self):
        u = self._make_user(first_name="John", last_name="Doe")
        assert u.full_name == "John Doe"

    def test_full_name_first_only(self):
        u = self._make_user(first_name="John", last_name="")
        assert u.full_name == "John"

    def test_full_name_empty(self):
        u = self._make_user(first_name="", last_name="")
        assert u.full_name == ""

    def test_display_name_with_full_name(self):
        u = self._make_user(first_name="John", last_name="Doe")
        assert u.display_name == "John Doe"

    def test_display_name_falls_back_to_username(self):
        u = self._make_user(first_name="", last_name="")
        assert u.display_name == "jdoe"

    def test_deactivate(self):
        u = self._make_user()
        u.deactivate()
        assert u.is_active is False

    def test_activate(self):
        u = self._make_user()
        u.deactivate()
        u.activate()
        assert u.is_active is True

    def test_update_email_valid(self):
        u = self._make_user()
        u.update_email("new@example.com")
        assert u.email == "new@example.com"

    def test_update_email_invalid_raises(self):
        u = self._make_user()
        with pytest.raises(ValueError, match="Invalid email"):
            u.update_email("not-an-email")

    def test_update_email_no_domain_raises(self):
        u = self._make_user()
        with pytest.raises(ValueError, match="Invalid email"):
            u.update_email("user@nodot")

    def test_to_dict(self):
        u = self._make_user()
        result = u.to_dict()
        assert result["username"] == "jdoe"
        assert result["email"] == "jdoe@example.com"
        assert result["full_name"] == "John Doe"
        assert result["is_active"] is True
        assert "created_at" in result
