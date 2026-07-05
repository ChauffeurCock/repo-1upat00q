"""Input validation functions."""

import re
from datetime import datetime


def validate_email(email: str) -> bool:
    """Validate an email address format."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def validate_phone(phone: str) -> bool:
    """Validate a phone number format (supports international formats)."""
    pattern = r"^\+?1?\d{9,15}$"
    cleaned = re.sub(r"[\s\-\(\)]", "", phone)
    return bool(re.match(pattern, cleaned))


def validate_url(url: str) -> bool:
    """Validate a URL format."""
    pattern = (
        r"^https?://"
        r"(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|"
        r"localhost|"
        r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"
        r"(?::\d+)?"
        r"(?:/?|[/?]\S+)$"
    )
    return bool(re.match(pattern, url, re.IGNORECASE))


def validate_ip_address(ip: str) -> bool:
    """Validate an IPv4 address."""
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
            if part != str(num):
                return False
        except ValueError:
            return False
    return True


def validate_date_string(date_str: str, fmt: str = "%Y-%m-%d") -> bool:
    """Validate a date string against a format."""
    try:
        datetime.strptime(date_str, fmt)
        return True
    except ValueError:
        return False
