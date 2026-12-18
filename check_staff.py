#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


REQUIRED = ("staff_id", "lastname", "firstname", "unit_id", "unit_name",
            "job_title", "education", "email", "hire_date", "updated_at")
JOBS = {"Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш",
        "Мэргэжилтэн", "Ахлах мэргэжилтэн", "Нягтлан бодогч", "Номын санч",
        "Инженер", "Менежер"}
DEGREES = {"Бакалавр", "Магистр", "Доктор"}
MARKERS = {"-", "0", "мэдээлэл байхгүй", "мэдээлэл байхгvй"}


def missing(value):
    text = (value or "").strip().lower()
    return not text or text in MARKERS


def read_date(text):
    # Хэлбэр болон хуанлийн бодит өдрийг хоёуланг шалгана.
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
        return None
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None


def check_uniqueness(rows):
    found = []
    seen = set()
    owners = {}
    for n, r in rows:
        key = tuple(sorted(r.items()))
        if key in seen:
            found.append((n, "U1 яг ижил мөр"))
            continue
        seen.add(key)
        sid = r["staff_id"]
        name = (r["lastname"], r["firstname"])
        if missing(sid) or any(missing(v) for v in name):
            continue
        if sid not in owners:
            owners[sid] = name
        elif owners[sid] != name:
            found.append((n, "U2 нэг ID өөр нэртэй хүнд олгогдсон"))
    return found


def check_completeness(rows):
    found = []
    for n, r in rows:
        for field in REQUIRED:
            if missing(r.get(field)):
                found.append((n, f"C1 {field} дутуу"))
        # Сонголттой талбар үнэхээр хоосон байж болно.
        # Харин зай эсвэл орлуулагч бичсэн бол тусад нь бүртгэнэ.
        for field in ("room", "ext_phone"):
            value = r.get(field)
            if value and missing(value):
                found.append((n, f"C2 {field} орлуулагч утгатай"))
    return found


def check_validity(rows):
    found = []
    patterns = {
        "staff_id": ("V1", r"S[0-9]{5}"),
        "ext_phone": ("V4", r"[0-9]{4}"),
        "room": ("V5", r"[0-9]{3}[а-яёөү]?"),
    }
    for n, r in rows:
        for field, (code, pattern) in patterns.items():
            value = r[field]
            if not missing(value) and not re.fullmatch(pattern, value):
                found.append((n, f"{code} {field} формат буруу"))

        email = r["email"]
        if not missing(email):
            address = r"[^@\s,;]+@[^@\s,;.]+(?:\.[^@\s,;.]+)+"
            if len(re.findall(address, email)) > 1:
                found.append((n, "V2 нэг нүдэнд олон и-мэйл"))
            elif not re.fullmatch(address, email):
                found.append((n, "V3 и-мэйл формат буруу"))

        for field in ("hire_date", "updated_at"):
            if missing(r[field]):
                continue
            day = read_date(r[field])
            if day is None:
                found.append((n, f"V6 {field} огноо буруу"))
            elif field == "hire_date" and day > AS_OF:
                found.append((n, "V7 ажилд орсон огноо ирээдүйд байна"))
    return found


def check_consistency(rows):
    found = []
    for n, r in rows:
        for field in ("lastname", "firstname"):
            value = r[field]
            if missing(value):
                continue
            if re.search(r"\s", value):
                found.append((n, f"S1 {field} илүү зайтай"))
            if re.search(r"[^А-Яа-яЁёӨөҮү\s-]", value):
                found.append((n, f"S2 {field} зөвшөөрөөгүй тэмдэгттэй"))
        if not missing(r["education"]) and r["education"] not in DEGREES:
            found.append((n, "S3 боловсролын бичлэг буруу"))
        if not missing(r["job_title"]) and r["job_title"] not in JOBS:
            found.append((n, "S4 албан тушаал жагсаалтад байхгүй"))
    return found


def check_accuracy(rows, units):
    found = []
    for n, r in rows:
        uid, name = r["unit_id"], r["unit_name"]
        if missing(uid):
            continue
        if uid not in units:
            found.append((n, "A1 нэгжийн код лавлахад байхгүй"))
        elif not missing(name) and name != units[uid]:
            found.append((n, "A2 нэгжийн нэр лавлахтай зөрсөн"))
    return found


def check_timeliness(rows):
    found = []
    for n, r in rows:
        day = read_date(r["updated_at"] or "")
        if day is not None and day < date(2024, 9, 1):
            found.append((n, "T1 хоёр жилээс илүү шинэчлээгүй"))
    return found


def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    # Эх өгөгдлийн утгыг өөрчлөлгүйгээр хослол бүрийг тоолно.
    keys = [(n, tuple(r[field] for field in qi)) for n, r in rows]
    counts = Counter(key for n, key in keys)
    return [n for n, key in keys if counts[key] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
