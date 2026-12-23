# G2 болон L01–L16 — Evidence Index

## 1. Repository

GitHub repository: https://github.com/Regun4k/inventory-system

## 2. Лабораторийн баримт

| Lab | Файл | Тайлбар |
|---|---|---|
| L01 | baseline.md | Суурь үнэлгээ |
| L02 | environment.md | Хөгжүүлэлтийн орчин |
| L03 | problem.md, process.md | Асуудал ба процесс |
| L04 | requirements.md | 8 User Story, 24 AC |
| L05 | backlog.md, risks.md | 8 milestone, эрсдэлийн төлөвлөгөө |
| L06 | ai.log.md, debug-log.md | AI болон алдаа оношилсон тэмдэглэл |
| L07 | traceability.md | 24 AC-ийн шалгах жишээ, PR-01 reversal кейс |
| L08 | reviews/G1.md, reviews/peer-review.md | G1 баримт ба PR #6 дээрх бодит COMMENTED peer feedback |
| L09 | erd.md | ERD, PK/FK/UNIQUE/CHECK |
| L10 | state-rules.md | DRAFT/POSTED/REVERSED/CANCELLED дүрэм |
| L11 | api-contract.md, architecture.md | API гэрээ ба давхаргын зааг |
| L12 | js-cases.md, frontend/test/inventory.test.js | Pure functions ба 11 Node tests |
| L13 | usability.md, frontend/index.html | Form, хайлт, Chromium browser/keyboard PASS; screen reader PENDING |
| L14 | http-observations.md, frontend/src/http.js, frontend/test/http.test.js | Fetch, loading/error/empty төлөв; 5 HTTP unit tests |
| L15 | design-review.md | Data/API/UI walkthrough, зөрчлийн шалгалт |
| L16 | reviews/G2.md | G2 хамгаалалтын асуулт, review matrix, backend-evidence.md |

## 3. GitHub нотолгоо

| Нотолгоо | Холбоос |
|---|---|
| Repository | https://github.com/Regun4k/inventory-system |
| L08 Issue | https://github.com/Regun4k/inventory-system/issues/5 |
| L08 PR #6 | https://github.com/Regun4k/inventory-system/pull/6 |
| L08 branch | https://github.com/Regun4k/inventory-system/tree/feature/lab08-g1-review |
| L09–L13 PR #8 | https://github.com/Regun4k/inventory-system/pull/8 |
| L09–L13 branch | https://github.com/Regun4k/inventory-system/tree/feature/lab13-data-api-js-ui |
| L14–L16 PR #9 | https://github.com/Regun4k/inventory-system/pull/9 |
| L14–L16 branch | https://github.com/Regun4k/inventory-system/tree/feature/lab16-async-ui-g2 |
| GitHub Actions | https://github.com/Regun4k/inventory-system/actions |

## 4. Бодит review ба шалгалтын төлөв (2026-12-23)

- tuvshe1 2026-11-30 PR #6 дээр COMMENTED peer feedback; багш Azaanaa 2026-12-14 PR #6 дээр APPROVED. Хувь хүний хамгаалалтын оноо тусдаа баталгаажаагүй.
- PR #8 дээр review submission бүртгэл олдоогүй; PR #8 тусдаа нээлттэй.
- G2 PR #9-ийн [багшийн санал](https://github.com/Regun4k/inventory-system/pull/9/files#r4909694212): unit test дангаараа browser/backend ажиллагааг батлахгүй; бодит нотолгоо шаардсан.
- Node unit tests: **16 PASS, 0 FAIL** (локал).
- FastAPI/SQLAlchemy дээр SQLite интеграцын тест: **11 PASS, 0 FAIL** (локал).
- Chromium/Playwright бодит browser: **17 PASS**, JS page error 0; [report](screenshots/browser-report.json).
- [01 Initial](screenshots/01-initial.png), [02 Validation](screenshots/02-validation.png), [03 Success](screenshots/03-success.png), [04 Warehouse B](screenshots/04-warehouse-b.png), [05 HTTP error](screenshots/05-http-error.png).
- [Backend нотолгоо болон ажиллуулах заавар](backend-evidence.md). MySQL 8.4 integration CI нь шинэ workflow; GitHub Actions дээр бодит төлөвийг шалгана.
- Бодит NVDA/VoiceOver шалгалт болон багшийн G2 хамгаалалт/эцсийн шийдвэр PENDING. Багшийн оноо зохиомлоор тэмдэглээгүй.
