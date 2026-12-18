import csv
import sys

# Файлын нэр оруулсан эсэхийг шалгах
if len(sys.argv) != 2:
    print("Файлын нэр оруулна уу.")
    sys.exit(1)

# Terminal-аас файлын нэр авах
filename = sys.argv[1]

# И-мэйлүүдийг хадгалах
emails = {}

# Алдааны тоо
errors = 0

# CSV файлыг унших
with open(filename, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

# 1. Мөрийн тоо шалгах
if len(rows) != 20:
    print(f"Мөрийн тоо буруу: {len(rows)} (20 байх ёстой)")
    errors += 1

# Мөр бүрийг шалгах
for i, row in enumerate(rows, start=2):

    # 2. Хоосон талбар шалгах
    for field in ["name", "email", "age", "country", "role"]:
        if not (row.get(field) or "").strip():
            print(f"Мөр {i}: {field} хоосон байна")
            errors += 1

    email = (row.get("email") or "").strip()
    age = (row.get("age") or "").strip()

    # 3. Давхардсан и-мэйл шалгах
    if email:
        if email in emails:
            print(f"Мөр {emails[email]}, {i}: {email} давхардсан")
            errors += 1
        else:
            emails[email] = i

        # 4. И-мэйлийн формат шалгах
        if email.count("@") != 1:
            print(f"Мөр {i}: {email} формат буруу")
            errors += 1
        else:
            local, domain = email.split("@")

            if (not local or "." not in domain
                    or domain.startswith(".")
                    or domain.endswith(".")
                    or " " in email):
                print(f"Мөр {i}: {email} формат буруу")
                errors += 1

    # 5. Насны хязгаар шалгах
    if age:
        try:
            age = int(age)

            if age <= 0 or age >= 120:
                print(f"Мөр {i}: age={age} мужаас гадуур")
                errors += 1

        except ValueError:
            print(f"Мөр {i}: нас бүхэл тоо биш")
            errors += 1

# Эцсийн үр дүн
print("-------------------------")
print(f"Нийт хэрэглэгч: {len(rows)}")
print(f"Нийт алдаа: {errors}")

if errors == 0:
    print("Өгөгдөл алдаагүй байна.")