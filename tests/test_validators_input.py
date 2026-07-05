"""Tests for input validators."""

from src.validators.input_validators import (
    validate_date_string,
    validate_email,
    validate_ip_address,
    validate_phone,
    validate_url,
)


class TestValidateEmail:
    def test_valid_email(self):
        assert validate_email("user@example.com") is True

    def test_valid_email_with_plus(self):
        assert validate_email("user+tag@example.com") is True

    def test_valid_email_subdomain(self):
        assert validate_email("user@mail.example.co.uk") is True

    def test_invalid_no_at(self):
        assert validate_email("userexample.com") is False

    def test_invalid_no_domain(self):
        assert validate_email("user@") is False

    def test_invalid_no_tld(self):
        assert validate_email("user@example") is False


class TestValidatePhone:
    def test_valid_international(self):
        assert validate_phone("+14155552671") is True

    def test_valid_with_spaces(self):
        assert validate_phone("+1 415 555 2671") is True

    def test_valid_with_dashes(self):
        assert validate_phone("415-555-2671") is True

    def test_invalid_too_short(self):
        assert validate_phone("12345") is False

    def test_invalid_letters(self):
        assert validate_phone("abc-def-ghij") is False


class TestValidateUrl:
    def test_valid_https(self):
        assert validate_url("https://example.com") is True

    def test_valid_http(self):
        assert validate_url("http://example.com/path") is True

    def test_valid_with_port(self):
        assert validate_url("http://localhost:8080") is True

    def test_valid_ip(self):
        assert validate_url("http://192.168.1.1/path") is True

    def test_invalid_no_scheme(self):
        assert validate_url("example.com") is False

    def test_invalid_ftp(self):
        assert validate_url("ftp://example.com") is False


class TestValidateIpAddress:
    def test_valid_ip(self):
        assert validate_ip_address("192.168.1.1") is True

    def test_valid_localhost(self):
        assert validate_ip_address("127.0.0.1") is True

    def test_valid_zeros(self):
        assert validate_ip_address("0.0.0.0") is True

    def test_invalid_too_few_octets(self):
        assert validate_ip_address("192.168.1") is False

    def test_invalid_too_many_octets(self):
        assert validate_ip_address("192.168.1.1.1") is False

    def test_invalid_octet_too_large(self):
        assert validate_ip_address("256.1.1.1") is False

    def test_invalid_negative_octet(self):
        assert validate_ip_address("-1.0.0.0") is False

    def test_invalid_leading_zeros(self):
        assert validate_ip_address("192.168.01.1") is False

    def test_invalid_non_numeric(self):
        assert validate_ip_address("abc.def.ghi.jkl") is False


class TestValidateDateString:
    def test_valid_date(self):
        assert validate_date_string("2024-01-15") is True

    def test_valid_date_custom_format(self):
        assert validate_date_string("15/01/2024", "%d/%m/%Y") is True

    def test_invalid_date(self):
        assert validate_date_string("2024-13-01") is False

    def test_invalid_format(self):
        assert validate_date_string("not-a-date") is False

    def test_invalid_day(self):
        assert validate_date_string("2024-02-30") is False
