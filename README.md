# Warehouse Management System

## Төслийн тухай

Энэ нь агуулахын бараа материалын бүртгэл, орлого, зарлага болон үлдэгдлийг хянах зориулалттай сургалтын төсөл юм. L09–L13 хүрээнд өгөгдлийн загвар, баримтын бизнес дүрэм, API гэрээ, JavaScript функц болон HTML demo-г боловсруулж байна.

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

## Ашиглах технологи

| Технологи | Зориулалт |
|---|---|
| JavaScript | Frontend interaction, хайлт, эрэмбэ, үлдэгдлийн тооцоо, validation |
| Node.js | JavaScript unit test ажиллуулах runtime (node --test) |
| Python | Төлөвлөсөн backend програмчлал |
| FastAPI | Төлөвлөсөн HTTP API давхарга; одоогоор design contract |
| SQLAlchemy | Төлөвлөсөн ORM / repository implementation |
| MySQL | Өгөгдлийн сангийн зорилтот систем; одоогоор ERD түвшний загвар |
| Git | Хувилбарын удирдлага |
| GitHub | Repository, branch, issue, pull request, review болон CI |

## Төслийн бүтэц

- README.md — төслийн зорилго, технологи, ажиллуулах заавар.
- package.json — npm test script.
- .github/workflows/node-tests.yml — Pull Request болон main руу push хийхэд Node тест ажиллуулах CI.
- docs/requirements.md — 8 User Story, 24 Acceptance Criteria.
- docs/evidence-index.md — лабораторийн баримт болон GitHub нотолгооны индекс.
- docs/erd.md — өгөгдлийн сангийн ERD, PK/FK/UNIQUE/CHECK дүрэм.
- docs/state-rules.md — DRAFT/POSTED/REVERSED/CANCELLED төлөвийн бизнес дүрэм.
- docs/api-contract.md — API endpoint, schema, status/error гэрээ.
- docs/architecture.md — UI, Router, Service, Repository, Database давхарга.
- docs/js-cases.md — JavaScript функц ба тестийн кейс.
- docs/usability.md — L13 accessibility checklist болон browser шалгалтын бүртгэл.
- frontend/index.html, frontend/styles.css — интерфейс.
- frontend/src/app.js — browser UI logic.
- frontend/src/inventory.js — хайлт, эрэмбэ, үлдэгдэл, validation pure functions.
- frontend/test/inventory.test.js — Node built-in test runner-ийн тестүүд.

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

## Ажиллуулах

Node.js 22 эсвэл түүнээс дээш хувилбар суулгасан орчинд repository root-оос npm test командыг ажиллуулна.

Frontend demo-г local web server ашиглан нээнэ. Жишээ нь: python -m http.server 8000; дараа нь http://localhost:8000/frontend/ хаягийг browser дээр нээнэ.

## Хэрэгжилтийн хязгаарлалт

L13 frontend нь одоогоор in-memory sample data ашигладаг demo юм. FastAPI/MySQL backend болон бодит API endpoint-тэй холбогдоогүй. API болон database-ийн баримт бичиг нь design contract бөгөөд backend runtime хэрэгжилт гэж үзэхгүй.

## Аюулгүй байдал

Нууц үг, API token, .env файл болон database dump-ийг GitHub-д оруулахгүй. Browser-д хэрэглэгчийн оруулсан текстийг textContent ашиглан харуулна.

## Төслийн одоогийн үе шат

L08-ийн PR #6 нь feature/lab08-g1-review салбарт тусдаа нээлттэй хэвээр. PR #8-ийн суурь салбарыг L08-ийн салбар болгож, L09–L13-ыг түүнээс хамааралтай дараагийн шат болгон байрлуулна. Peer review-ийн COMMENTED шийдвэр байгаа боловч багшийн үнэлгээ болон хувь хүний хамгаалалт хийгдээгүй тул G1 PASS эсвэл merge болсон гэж тэмдэглэхгүй.
