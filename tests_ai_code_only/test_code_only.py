import pytest

from validators import is_valid_email, password_strength


# --- is_valid_email tests ---


@pytest.mark.parametrize(
    "email",
    [
        "user@example.com",
        "admin@company.org",
        "a@b",  # Boundary: minimum '@' + minimal local/domain parts
        "@",  # Boundary: only '@' (current implementation returns True)
    ],
)
def test_is_valid_email_valid(email):
    assert is_valid_email(email) is True


@pytest.mark.parametrize(
    "email",
    [
        "",  # Boundary: empty string, no '@'
        "plainaddress",  # Negative: missing '@'
        "user@test.com",  # Negative: blocked domain
        "@test.com",  # Boundary: ends with '@test.com'
        "user@sub.test.com",  # Boundary: ends with '@test.com'
    ],
)
def test_is_valid_email_invalid(email):
    assert is_valid_email(email) is False


def test_is_valid_email_case_sensitivity_boundary():
    # Current implementation is case-sensitive on endswith("@test.com")
    assert is_valid_email("user@TEST.COM") is True


# --- password_strength tests ---


@pytest.mark.parametrize(
    "pw",
    [
        "",  # Boundary: length 0 (< 8)
        "a1b2c3d",  # Boundary: length 7 (< 8)
        "1234567",  # Boundary: length 7, digits only
        "abcdefg",  # Boundary: length 7, letters only
    ],
)
def test_password_strength_weak(pw):
    assert password_strength(pw) == "weak"


@pytest.mark.parametrize(
    "pw",
    [
        "abcdefgh",  # Boundary: length 8, letters only
        "12345678",  # Boundary: length 8, digits only
        "!@#$%^&*",  # Negative: length 8, symbols only (no alpha, no digit)
        "!!!!!!!!!!",  # Negative: longer symbols-only password
    ],
)
def test_password_strength_medium(pw):
    assert password_strength(pw) == "medium"


@pytest.mark.parametrize(
    "pw",
    [
        "abcdefg1",  # Boundary: length 8, alpha + digit
        "1234567a",  # Boundary: length 8, digit + alpha
        "Secret123!",  # Normal: strong password with symbols
    ],
)
def test_password_strength_strong(pw):
    assert password_strength(pw) == "strong"