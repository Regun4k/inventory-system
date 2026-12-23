# G2 — Бодит backend/API холболтын нотолгоо

Багшийн [PR #9 санал](https://github.com/Regun4k/inventory-system/pull/9/files#r4909694212)-д unit test нь браузерын болон backend интеграцын ажиллагааг дангаараа батлахгүй гэж тэмдэглэсэн. Энэ засвараар frontend → FastAPI → SQLAlchemy → өгөгдлийн сан гэсэн бодит урсгал нэмэв.

## Ажиллуулах (SQLite, компьютер дээр MySQL суулгаагүй үед)

Repository root-оос:

```bash
python -m pip install -r requirements-dev.txt
python -m backend.seed
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

- UI: http://127.0.0.1:8000/frontend/
- Swagger: http://127.0.0.1:8000/docs
- API: http://127.0.0.1:8000/api/v1/products

Бараа нэмээд хуудсаа refresh хийхэд өгөгдөл хэвээр. Бүх агуулахыг сонгоход P01 = 12, Агуулах B-г сонгоход P01 = 2. Хөдөлгөөнгүй бүртгэлтэй SKU = 0, байхгүй SKU хайхад олдсонгүй.

## MySQL 8.4 (Docker Compose)

```bash
docker compose up -d --wait
export DATABASE_URL='mysql+pymysql://inventory:inventory-local-only@127.0.0.1:3306/inventory?charset=utf8mb4'
python -m backend.seed
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

PowerShell-д `$env:DATABASE_URL = "mysql+pymysql://inventory:inventory-local-only@127.0.0.1:3306/inventory?charset=utf8mb4"` гэж тохируулна. Жишээ нууц үг нь зөвхөн дотоод сургалтын DB-д зориулагдсан; жинхэнэ нууц үг, DB dump commit хийхгүй. Seed нь өгөгдөл устгахгүй, анхны demo баримтыг давхардуулахгүй.

## Шалгалт

```bash
npm test
python -m pytest -q tests/test_api.py
python -m playwright install chromium
python tests/browser_e2e.py --output browser-evidence
```

- Node: **16/16 PASS** (2026-12-23, локал Node 24).
- API/SQLAlchemy SQLite: **11/11 PASS** (2026-12-23, Python 3.12).
- Browser: **17/17 PASS** (2026-12-23, Chromium 158 + Playwright, бодит FastAPI/SQLite). [Report](screenshots/browser-report.json), [initial](screenshots/01-initial.png), [validation](screenshots/02-validation.png), [success](screenshots/03-success.png), [warehouse B](screenshots/04-warehouse-b.png), [HTTP error](screenshots/05-http-error.png).
- MySQL: `.github/workflows/g2-integration.yml` нь тусдаа MySQL 8.4 service дээр API тест, мөн бодит FastAPI + MySQL + Chromium-ыг ажиллуулна. CI-ийн бодит үр дүнг GitHub Actions дээр шалгана.
- API тест нь DB-ийн unique/FK constraint, зэрэгцээ post, DRAFT/POSTED/REVERSED/CANCELLED, 409 stock conflict, бүх мөрийн rollback, 422 invalid quantity, хоёр агуулах, 0 үлдэгдэл, хөдөлгөөний бүртгэлийг шалгана.
- L14 fixture mode нь тусдаа хэвээр: `/frontend/?source=fixture`. Fault route (404, network, parse error) нь UI-ийн алдааны төлөвийг шалгах зориудын mock; бодит backend ажиллагааг нотлохгүй.
- Багшийн хамгаалалт болон физик screen reader (VoiceOver/NVDA) тусдаа шалгалт хэвээр. Бүрэн production system биш: хэрэглэгчийн эрх, нэвтрэлт, тайлан, migration, бүрэн document UI дараагийн шатны ажил.

## Г2 хамгаалалтын demo

1. Бодит UI-г ажиллуулж шинэ SKU бүртгээд refresh хийнэ. Дахин ижил SKU нэмэхэд 409, хоосон SKU-д 422 гарахыг Swagger-аас харуулна.
2. B агуулахыг сонгож, P01-ийн 2 ширхэг үлдэгдэл болон шинэ барааны 0 үлдэгдлийг харуулна.
3. Swagger-аас `POST /api/v1/documents` ашиглан warehouse_id=2, type=issue, P01-ийн product_id, quantity=3 гэсэн DRAFT үүсгэнэ. `POST /api/v1/documents/{id}/post` 409 INSUFFICIENT_STOCK буцаана. B=2, A=10 хэвээр.
4. B-д 1 ширхэг зарлагын DRAFT үүсгэж батлаад, дахин post хийхэд 409 болохыг харуулна. Reversal хийж B=2 болгож, давтан reversal-д 409 гарахыг шалгана.
5. Бодит browser report болон screenshot-уудын холбоосыг үзүүлнэ. Хиймлээр PASS/багшийн оноо бичихгүй.
