import pytest
from validators import is_valid_email, password_strength


# 1. Зөв и-мэйл шалгах (Positive test)
@pytest.mark.parametrize("email", [
    "user@example.com",
    "student@school.edu",
    "a@b.co",
    "admin@company.org",
])
def test_valid_email(email):
    assert is_valid_email(email) is True


# 2. Буруу и-мэйл шалгах (Negative test)
@pytest.mark.parametrize("email", [
    "",                 # Хоосон утга
    "username",         # @ байхгүй
    "a@b@c.com",        # Хоёр @ тэмдэгтэй
    "user@gmail",       # Домэйнд цэг байхгүй
    "@gmail.com",       # @-ийн өмнөх хэсэг хоосон
    "user@test.com",    # Хориглосон домэйн
])
def test_invalid_email(email):
    assert is_valid_email(email) is False


# 3. Сул нууц үг шалгах (Boundary test)
@pytest.mark.parametrize("pw", [
    "",                 # 0 тэмдэгт
    "abc",              # 3 тэмдэгт
    "1234567",          # 7 тэмдэгт
    "abcdef1",          # 7 тэмдэгт, үсэг болон тоотой
])
def test_weak_password(pw):
    assert password_strength(pw) == "weak"


# 4. Дунд түвшний нууц үг шалгах
@pytest.mark.parametrize("pw", [
    "abcdefgh",         # 8 үсэг
    "12345678",         # 8 тоо
    "!!!!!!!!",         # 8 тусгай тэмдэгт
    "abcdefghij",       # 10 үсэг
])
def test_medium_password(pw):
    assert password_strength(pw) == "medium"


# 5. Хүчтэй нууц үг шалгах
@pytest.mark.parametrize("pw", [
    "abcdefg1",         # 8 тэмдэгт, нэг тоотой
    "1234567a",         # 8 тэмдэгт, нэг үсэгтэй
    "Password123",      # Үсэг болон тоотой
    "Hello123!",        # Үсэг, тоо, тусгай тэмдэгттэй
])
def test_strong_password(pw):
    assert password_strength(pw) == "strong"