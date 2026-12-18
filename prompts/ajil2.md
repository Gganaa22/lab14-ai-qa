# Ажил 2 — AI ашиглан нэгжийн тест бичих

## Туршилт 1 — Зөвхөн код өгсөн

- AI хэрэгсэл: Gemini
- Загвар: Auto (автомат сонголт)
- Огноо: 2026-12-18

### Prompt

Чи программ хангамжийн QA инженер гэж үз.

Дараах Python кодод зориулж pytest ашиглан
нэгжийн тестүүд бичиж өг.

- Энгийн болон сөрөг нөхцөлүүдийг шалгах.
- Boundary value testing ашиглах.
- Хоёр функцийг хоёуланг шалгах.
- Кодыг энгийн, ойлгомжтой бичих.
- validators.py файлаас функцүүдийг импортлох.
- Зөвхөн тестийн кодыг гаргах.

```python
def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

### AI-ийн хариулт

Gemini нийт 21 тест үүсгэсэн.

Бүрэн код: [test_code_only.py](../tests_ai_code_only/test_code_only.py)

### Туршилтын үр дүн

- Нийт тест: 21
- PASSED: 20
- FAILED: 1
- Хугацаа: 1.86 секунд

Унасан тест: test_is_valid_email_invalid[user@sub.test.com]

Хүлээгдсэн үр дүн: False
Бодит үр дүн: True

Гаралт: [pytest-ai-code-only.txt](../results/pytest-ai-code-only.txt)