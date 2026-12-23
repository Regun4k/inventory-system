# Warehouse Management System

## Төслийн тухай

Энэ нь агуулахын бараа материалын бүртгэл, орлого, зарлага болон үлдэгдлийг хянах зориулалттай сургалтын төсөл юм. L09–L16 хүрээнд өгөгдлийн загвар, баримтын бизнес дүрэм, API гэрээ, JavaScript, DOM, HTTP fetch болон G2 review материал боловсруулна.

## Миний зорилго

1. JavaScript болон Python ашиглан өгөгдөл боловсруулах чадвараа сайжруулах.
2. SQL болон MySQL ашиглан өгөгдлийн сантай ажиллаж сурах.
3. User Story, Acceptance Criteria болон бизнес дүрэм боловсруулах.
4. GitHub Issue, Branch, Commit, Pull Request, peer review ашиглаж сурах.
5. Агуулахын системийг лаборатори бүрийн шаардлагад нийцүүлэн үе шаттай хөгжүүлэх.

## Хэрэглэгчид

- **Агуулахын ажилтан** — барааны орлого, зарлагын баримт бэлтгэнэ.
- **Менежер** — барааны үлдэгдэл болон тайланг хянана.
- **Админ** — бараа, агуулах, хэрэглэгчийн мэдээллийг удирдана.

## Үндсэн боломжууд

- Бараа болон SKU бүртгэх, давхардлыг шалгах.
- Орлого, зарлагын баримт үүсгэх, батлах, буцаалтаар залруулах дүрэм.
- Агуулах тус бүрийн болон нийт үлдэгдлийг хянах.
- Бага үлдэгдэлтэй барааг илрүүлэх.
- Барааны хөдөлгөөний түүхийг төлөвлөх.
- SKU эсвэл нэрээр бараа хайх.
- Form validation, empty state болон keyboard focus-той frontend demo.
- HTTP fetch ашиглан JSON fixture ачаалж, loading/success/empty/error төлөв харуулах.

## Ашиглах технологи

| Технологи | Зориулалт |
|---|---|
| JavaScript | Frontend interaction, хайлт, эрэмбэ, үлдэгдлийн тооцоо, validation, Fetch API |
| Node.js 22 | JavaScript unit test ажиллуулах runtime (node --test) |
| Python | FastAPI backend болон L14 static HTTP server |
| FastAPI | Бодит HTTP API; бараа, агуулах, үлдэгдэл, баримт, хөдөлгөөн |
| SQLAlchemy | ORM, өгөгдлийн сангийн query ба transaction |
| MySQL | Өгөгдлийн сан (MySQL 8.4 CI/Compose, локал SQLite сонголт) |
| Git | Хувилбарын удирдлага |
| GitHub | Repository, branch, issue, pull request, review болон CI |

## Төслийн бүтэц

- README.md — төслийн зорилго, технологи, ажиллуулах заавар.
- package.json — npm test script.
- .github/workflows/node-tests.yml — Pull Request болон main руу push хийхэд Node тест ажиллуулах CI.
- docs/requirements.md — 8 User Story, 24 Acceptance Criteria.
- docs/evidence-index.md — лабораторийн баримт болон GitHub нотолгооны индекс.
- docs/environment.md — хөгжүүлэлтийн орчин.
- docs/erd.md — өгөгдлийн сангийн ERD, PK/FK/UNIQUE/CHECK дүрэм.
- docs/state-rules.md — DRAFT/POSTED/REVERSED/CANCELLED төлөвийн бизнес дүрэм.
- docs/api-contract.md — API endpoint, schema, status/error гэрээ.
- docs/architecture.md — UI, Router, Service, Repository, Database давхарга.
- docs/traceability.md — Acceptance Criteria болон тестийн уялдаа.
- docs/backlog.md, docs/risks.md — ажлын төлөвлөгөө ба эрсдэлийн бүртгэл.
- docs/ai.log.md, docs/debug-log.md — AI ашиглалт ба алдаа оношилсон тэмдэглэл.
- docs/js-cases.md — JavaScript функц ба тестийн кейс.
- docs/usability.md — L13 accessibility checklist болон browser шалгалтын бүртгэл.
- docs/http-observations.md — L14 Fetch/HTTP туршилтын тэмдэглэл.
- docs/design-review.md — L15 Data/API/UI walkthrough.
- docs/reviews/G1.md, docs/reviews/G2.md — G1/G2 review материал.
- frontend/index.html, frontend/styles.css — интерфейс.
- frontend/src/app.js — browser UI logic.
- frontend/src/inventory.js — хайлт, эрэмбэ, үлдэгдэл, validation pure functions.
- frontend/src/http.js — Fetch API болон HTTP error handling.
- frontend/data/products.json — L14 static JSON fixture.
- frontend/test/ — Node built-in test runner-ийн тестүүд.
- backend/ — FastAPI router, SQLAlchemy model, service, demo seed.
- tests/ — API/DB integration ба Chromium browser evidence.
- docs/backend-evidence.md — G2 засвар, ажиллуулах болон хамгаалалтын заавар.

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
| L08 | G1 review ба суурийн дүгнэлт |
| L09 | Өгөгдлийн сангийн ERD, түлхүүр ба холбоос |
| L10 | Баримтын мөр, төлөв, батлалт ба буцаалтын дүрэм |
| L11 | API гэрээ ба layered architecture |
| L12 | JavaScript pure functions ба unit test |
| L13 | DOM, form validation, хайлт ба accessibility |
| L14 | Асинхрон UI ба HTTP туршилт |
| L15 | Зохиомжийн walkthrough ба нөхөн ажил |
| L16 | G2 review ба зохиомжийн дүгнэлт |

## Ажиллуулах

Repository root-оос Python 3.12 ба Node.js 22+ орчинд:

```bash
python -m pip install -r requirements-dev.txt
python -m backend.seed
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Browser: http://127.0.0.1:8000/frontend/
Swagger/API: http://127.0.0.1:8000/docs

SQLite нь локал дадлагын default; MySQL 8.4 нь `compose.yaml`, `DATABASE_URL` болон CI service-ээр дэмжигдэнэ. [MySQL болон G2 нотолгооны заавар](docs/backend-evidence.md).

```bash
npm test
python -m pytest -q tests/test_api.py
python -m playwright install chromium
python tests/browser_e2e.py --output browser-evidence
```

L14-ийн static HTTP дадлага: `python -m http.server 8000` дараа `http://localhost:8000/frontend/?source=fixture`.

## Хэрэгжилтийн хязгаарлалт

G2 засварын дараа барааны жагсаалт, бүртгэл, агуулахын шүүлт бодит API/DB-тэй холбогдсон. Баримтын post, reversal, cancel, хөдөлгөөний түүх Swagger/API-аар шалгагдана. L14-ийн static JSON fixture нь тусдаа сургалтын горим. Нэвтрэлт, эрхийн удирдлага, бүрэн баримтын GUI нь дараагийн шат. Багшийн G2 хамгаалалт, бодит screen reader шалгалт үргэлж тусдаа.

## Аюулгүй байдал

Нууц үг, API token, `.env` файл болон database dump-ийг GitHub-д оруулахгүй. Browser-д хэрэглэгчийн оруулсан текстийг `textContent` ашиглан харуулна.

## Төслийн одоогийн үе шат

- L08 PR #6: peer review COMMENTED; багш Azaanaa 2026-12-14-нд APPROVED. Хувь хүний хамгаалалтын оноо тусдаа баталгаажаагүй.
- L09–L13 PR #8: L08 branch-аас хамааралтай өөрчлөлтүүд.
- L14–L16 PR #9: L13 branch дээр суурилсан дараагийн өөрчлөлтүүд.
- Unit test болон browser keyboard шалгалтын үр дүнг evidence index-д тэмдэглэнэ. PR merge, багшийн review, хамгаалалтын PASS нь тусдаа шийдвэр хэвээр.
