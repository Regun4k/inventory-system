# Warehouse Management System

## Төслийн тухай
Агуулахын бараа материалын бүртгэл, орлого, зарлага, үлдэгдлийг хянах сургалтын төсөл.

## Хэрэглэгчид
- Агуулахын ажилтан — барааны орлого, зарлага бүртгэнэ.
- Менежер — үлдэгдэл болон тайлан хянана.
- Админ — бараа, хэрэглэгчийн мэдээлэл удирдана.

## Ашиглах технологи
JavaScript, Node.js, Python, FastAPI, SQLAlchemy, MySQL, Git, GitHub.

## Лабораторийн ажлууд

| Lab | Агуулга |
|---|---|
| L01 | Төслийн эхлэл |
| L02 | GitHub ба хөгжүүлэлтийн орчин |
| L03 | Асуудал ба процесс |
| L04 | User Story ба Acceptance Criteria |
| L05 | Хамрах хүрээ ба эрсдэл |
| L06 | AI ашиглалт ба алдаа оношлох |
| L07 | Шаардлагын уялдаа |
| L08 | Repository review-ийн өмнөх үеийн ажил |
| L09 | Өгөгдлийн сангийн ERD, түлхүүр ба холбоос |
| L10 | Баримт, мөр, stock movement болон төлөвийн дүрэм |
| L11 | API гэрээ ба архитектурын хил |
| L12 | JavaScript pure functions ба unit test |
| L13 | DOM, form validation, хайлт, accessibility |

## L09–L13 файлууд
- `docs/erd.md` — өгөгдлийн загвар, ERD
- `docs/state-rules.md` — баримтын төлөв ба бизнес дүрэм
- `docs/api-contract.md` — API endpoint, schema, status/error
- `docs/architecture.md` — frontend/router/service/repository/database flow
- `docs/js-cases.md` — JS кейс, test scenarios
- `docs/usability.md` — UI accessibility ба manual checklist
- `frontend/src/inventory.js` — хайлт, эрэмбэ, balance, validation
- `frontend/src/app.js` — demo UI logic
- `frontend/index.html`, `frontend/styles.css` — интерфейс
- `frontend/test/inventory.test.js` — unit tests

## Ажиллуулах
Node.js суулгасан орчинд repository root-оос:

```bash
npm test
```

Frontend demo-г `frontend/index.html` файлыг browser-оор нээж шалгана.

**Анхаарах:** L13 demo одоогоор in-memory sample data ашиглана. FastAPI/MySQL backend болон бодит API endpoint-тэй холбогдоогүй. API болон DB-ийн баримт бичиг нь гэрээ/загвар бөгөөд runtime хэрэгжилт гэж үзэхгүй.

## Аюулгүй байдал
Нууц үг, API token, `.env` файл болон database dump-ийг GitHub-д оруулахгүй.
