# Ажил 3 — Playwright Self-healing

- AI хэрэгсэл: ChatGPT
- Загвар: GPT-6
- Огноо: 2026-12-19

## Prompt

Чи Playwright автомат тестийн инженер гэж үз.

Хуучин UI дээр дараах локатор ажилладаг байсан.

await page.locator('#loginBtn').click();

Гэвч UI шинэчлэгдсэний дараа дараах алдаа гарсан.

TimeoutError: locator.click: Timeout 10000ms exceeded.

Шинэ HTML бүтэц:

```html
<!DOCTYPE html>
<html lang="mn">
<head>
<meta charset="utf-8">
<title>Нэвтрэх — v2 (шинэчилсэн дизайн)</title>
</head>
<body>
  <header><h1>Тавтай морил</h1></header>
  <main>
    <form class="auth-form">
      <div class="field">
        <input name="user_email" type="email"
        placeholder="И-мэйл хаяг">
      </div>
      <div class="field">
        <input name="user_password" type="password"
        placeholder="Нууц үг">
      </div>
      <button class="btn btn-primary" type="submit">
        Нэвтрэх
      </button>
    </form>
  </main>
</body>
</html>
```

Даалгавар:

1. Эвдэрсэн #loginBtn локаторын оронд шинэ CSS
   локатор санал болго.
2. Яагаад уг локаторыг сонгосноо тайлбарла.
3. Итгэлцлийн үндэслэлээ тайлбарла.
4. Playwright TypeScript тестийн жишээ бич.
5. getByRole ашиглахгүй байх.

## AI-ийн хариулт

Санал болгосон локатор:

```typescript
await page.locator(
  'form.auth-form button[type="submit"]'
).click();
```

### Сонгосон үндэслэл

- Нэвтрэх формыг auth-form классаар тодорхойлсон.
- Форм дотор ганц submit төрлийн товч байгаа.
- Хуучин loginBtn ID-аас хамааралгүй.
- Товчны загварын класс өөрчлөгдсөн ч ажиллах боломжтой.

### Итгэлцлийн түвшин

Өндөр. Өгөгдсөн HTML бүтцэд уг нөхцөлийг
хангах ганц товч байгаа.

### Эрсдэл

auth-form класс өөрчлөгдөх эсвэл олон submit
товч нэмэгдэх үед дахин эвдрэх боломжтой.

### Туршилтын үр дүн

- Self-healing V2 — 1 passed (3.8s)
- Semantic V1 — 1 passed (3.7s)
- Semantic V2 — 1 passed (3.0s)

[Тестийн бүрэн код](../tests_pw/login.spec.ts)