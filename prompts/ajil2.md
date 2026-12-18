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

## Туршилт 2 — Спецификаци болон код өгсөн

- AI хэрэгсэл: ChatGPT
- Загвар: GPT-6
- Огноо: 2026-12-18

### Prompt

Чи программ хангамжийн QA инженер гэж үз.

Дараах validators.py файлын спецификаци болон
хэрэгжүүлэлтийг шинжилж pytest ашиглан нэгжийн
тестүүд бичиж өг.

Шаардлага:
- Код спецификациас зөрвөл тестийг СПЕЦИФИКАЦИЙН
  дагуу бич.
- Positive, negative, boundary test хамруулах.
- Спецификацийн бүх дүрмийг шалгах.
- Хоёр функцийг хоёуланг шалгах.
- pytest.mark.parametrize ашиглах.
- Энгийн ойлгомжтой код бичих.
- validators.py файлыг өөрчлөхгүй.
- Тодорхойгүй шаардлагыг тусад нь тайлбарлах.

validators.py:

"""
СПЕЦИФИКАЦИ (бизнесийн шаардлага):

is_valid_email(email):
1. '@' тэмдэгт яг НЭГ байх ёстой.
2. '@'-ийн ДАРААХ хэсэгт дор хаяж нэг '.' байх ёстой.
3. '@'-ийн өмнөх хэсэг хоосон биш байх ёстой.
4. test.com домэйныг хүлээж авахгүй.
Бүгд биелвэл True, эс бөгөөс False.

password_strength(pw):
'weak' — урт < 8
'medium' — урт >= 8, гэхдээ тоо ЭСВЭЛ үсэг дутуу
'strong' — урт >= 8, дор хаяж нэг тоо БА нэг үсэгтэй
"""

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

ChatGPT нийт 22 тест үүсгэсэн.

- Positive testing
- Negative testing
- Boundary value testing

Илрүүлсэн зөрүү:

1. @ тэмдгийн тоог шалгаагүй.
2. Домэйнд цэг байгаа эсэхийг шалгаагүй.
3. @ тэмдгийн өмнөх хэсэг хоосон эсэхийг шалгаагүй.

Бүрэн код: [test_validators.py](../tests_ai/test_validators.py)

### Үр дүн

- Засварын өмнө: 3 failed, 19 passed
- Засварын дараа: 22 passed