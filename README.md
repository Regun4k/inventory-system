# Warehouse Management System

## Төслийн тухай

Энэ нь агуулахын бараа материалын бүртгэл, орлого, зарлага болон үлдэгдлийг хянах зориулалттай сургалтын төсөл юм. L09–L16 хүрээнд өгөгдлийн загвар, баримтын бизнес дүрэм, API гэрээ, JavaScript, DOM, HTTP fetch болон G2 review материал боловсруулна.

## Миний зорилго

1. JavaScript болон Python ашиглан өгөгдөл боловсруулах чадвараа сайжруулах.
2. SQL болон MySQL ашиглан өгөгдлийн сантай ажиллаж сурах.
3. User Story, Acceptance Criteria болон бизнес дүрэм боловсруулах.
4. GitHub Issue, Branch, Commit, Pull Request, peer review ашиглаж сурах.
5. Агуулахын системийг лаборатори бүрийн шаардлагад нийцүүлэн хөгжүүлэх.

## Хэрэглэгчид

- Агуулахын ажилтан — барааны орлого, зарлагын баримт бэлтгэнэ.
- Менежер — барааны үлдэгдэл болон тайланг хянана.
- Админ — бараа, агуулах, хэрэглэгчийн мэдээллийг удирдана.

## Үндсэн боломжууд

- Бараа болон SKU бүртгэх, давхардлыг шалгах.
- Орлого, зарлагын баримтын төлөвийг удирдах.
- Агуулах тус бүрийн үлдэгдлийг хянах.
- Бараа хайх, эрэмбэлэх.
- Form validation болон accessibility feedback.
- HTTP fetch ашиглан JSON fixture ачаалж, loading/success/empty/error төлөв харуулах.

## Ашиглах технологи

| Технологи | Зориулалт |
|---|---|
| JavaScript | Frontend, өгөгдөл боловсруулах, fetch |
| Node.js 22 | Unit test |
| Python | Local static HTTP server, төлөвлөсөн backend |
| FastAPI | Төлөвлөсөн API backend |
| SQLAlchemy / MySQL | Төлөвлөсөн persistence |
| Git / GitHub | Version control, PR, CI |

## Төслийн бүтэц

- `frontend/index.html`, `frontend/styles.css` — UI.
- `frontend/src/app.js` — DOM болон UI state.
- `frontend/src/inventory.js` — pure function-ууд.
- `frontend/src/http.js` — fetch болон HTTP error handling.
- `frontend/data/products.json` — L14 static JSON fixture.
- `frontend/test/` — Node built-in unit tests.
- `docs/` — лабораторийн баримт, ERD, API, review.

## Лабораторийн ажлууд

| Lab | Агуулга |
|---|---|
| L01–L08 | Суурь шаардлага, Git, G1 |
| L09 | Агуулахын өгөгдлийн загвар |
| L10 | Баримт, мөр, төлөв ба хөдөлгөөн |
| L11 | API гэрээ ба архитектур |
| L12 | JavaScript өгөгдөл боловсруулах |
| L13 | DOM, form ба хүртээмжтэй UI |
| L14 | Асинхрон UI ба HTTP туршилт |
| L15 | Зохиомжийн walkthrough ба нөхөн ажил |
| L16 | G2 review ба зохиомжийн дүгнэлт |

## Ажиллуулах

Node.js 22 суулгасан бол repository root дээр:

```bash
npm test
```

Frontend-ийг local HTTP server-ээр ажиллуулах:

```bash
python -m http.server 8000
```

Дараа нь `http://localhost:8000/frontend/` хаягийг browser дээр нээнэ.

## Хязгаарлалт

L14-ийн `frontend/data/products.json` нь fetch дадлагын static fixture. FastAPI/MySQL backend хараахан холбогдоогүй. API болон database-ийн баримт бичиг нь design contract болохоос production backend implementation биш. Browser accessibility болон G2 хамгаалалтыг бодитоор шалгаагүй бол PASS гэж тэмдэглэхгүй.

## Аюулгүй байдал

Нууц үг, API token, .env файл болон database dump-ийг GitHub-д оруулахгүй. Хэрэглэгчийн оруулсан текстийг DOM-д `textContent` ашиглан харуулна.
