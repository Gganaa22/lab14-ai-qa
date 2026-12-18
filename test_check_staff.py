"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import (check_uniqueness, check_completeness, check_validity,
                         check_consistency, check_accuracy, check_timeliness, k_anonymity)


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []


def codes(found):
    return [(n, reason.split()[0]) for n, reason in found]


def test_id_collision():
    assert codes(check_uniqueness(rows_of(row(), row(firstname="Сүх")))) == [(3, "U2")]


def test_same_owner_changed_room():
    assert check_uniqueness(rows_of(row(), row(room="321а"))) == []


def test_missing_fields():
    data = rows_of(row(email=""), row(room="мэдээлэл байхгvй"), row(ext_phone="0"))
    assert codes(check_completeness(data)) == [(2, "C1"), (3, "C2"), (4, "C2")]
    assert check_validity(data) == []


def test_optional_blank():
    assert check_completeness(rows_of(row(room="", ext_phone=""))) == []


def test_invalid_formats():
    data = rows_of(row(staff_id="S123"), row(email="a@b.co, c@d.mn"),
                   row(email="x@@a.mn"), row(ext_phone="123"), row(room="321a"),
                   row(hire_date="2025-02-29"), row(hire_date="2026-09-02"))
    assert codes(check_validity(data)) == [(2, "V1"), (3, "V2"), (4, "V3"),
                                          (5, "V4"), (6, "V5"), (7, "V6"), (8, "V7")]


def test_valid_formats():
    assert check_validity(rows_of(row(room="321а", ext_phone="0012",
                                      hire_date="2026-09-01"))) == []


def test_wrong_spelling():
    data = rows_of(row(lastname=" Бат"), row(firstname="Бoлд"),
                   row(education="Магистр "), row(job_title="XYZ"))
    assert codes(check_consistency(data)) == [(2, "S1"), (3, "S2"), (4, "S3"), (5, "S4")]


def test_clean_spelling():
    assert check_consistency(rows_of(row(firstname="Өлзий-Үүл"))) == []


def test_wrong_unit():
    data = rows_of(row(unit_id="U99"), row(unit_name="Бусад"))
    assert codes(check_accuracy(data, {"U01": row()["unit_name"]})) == [(2, "A1"), (3, "A2")]


def test_matching_unit():
    assert check_accuracy(rows_of(row()), {"U01": row()["unit_name"]}) == []


def test_old_record():
    assert codes(check_timeliness(rows_of(row(updated_at="2024-08-31")))) == [(2, "T1")]


def test_exactly_two_years():
    assert check_timeliness(rows_of(row(updated_at="2024-09-01"), row())) == []


def test_invalid_date_counted_once():
    data = rows_of(row(updated_at="2023-02-29"))
    assert codes(check_validity(data)) == [(2, "V6")]
    assert check_timeliness(data) == []


def test_unique_combination():
    data = rows_of(row(), row(firstname="Бат"), row(education="Доктор"))
    assert k_anonymity(data) == [4]
