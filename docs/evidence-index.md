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
| L13 | usability.md, frontend/index.html | Form, хайлт, accessibility кодын хамгаалалт; browser шалгалт PENDING |
| L14 | http-observations.md, frontend/src/http.js, frontend/test/http.test.js | Fetch, loading/error/empty төлөв; 5 HTTP unit tests |
| L15 | design-review.md | Data/API/UI walkthrough, зөрчлийн шалгалт |
| L16 | reviews/G2.md | G2 хамгаалалтын асуулт ба review matrix |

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

## 4. Бодит review ба шалгалтын төлөв

- tuvsh1 хэрэглэгч PR #6 дээр 2026-11-30-нд COMMENTED feedback үлдээсэн. Энэ нь бодит peer feedback боловч APPROVED биш. Санал болгосон давтан reversal кейс docs/traceability.md-ийн PR-01 жишээ болон backlog-д туссан.
- PR #8 дээр review submission бүртгэл олдоогүй; PR #8 тусдаа нээлттэй байна.
- Багшийн оноо, хувь хүний хамгаалалт, G1/G2 эцсийн шийдвэр одоогоор NOT REVIEWED.
- L12 unit tests: 11 PASS, 0 FAIL (GitHub Actions).
- L14 HTTP unit tests: 5 PASS, 0 FAIL (GitHub Actions).
- L14–L16 нийлбэр unit tests: 16 PASS, 0 FAIL; GitHub Actions run #11: https://github.com/Regun4k/inventory-system/actions/runs/49222815130.
- L13 browser/keyboard шалгалт: PENDING — Chromium/Playwright run log баталгаажаагүй.
- L13 screenshot evidence: PENDING — docs/screenshots/ui-keyboard-evidence.webp файл repository-д байхгүй.
- L13 screen reader шалгалт: PENDING — бодит туслах технологиор шалгаагүй.
- L14 browser fetch fixture-ийн 404/network/invalid JSON/retry сценарийн гар шалгалт: PENDING.

Файл байгаа нь багшийн үнэлгээ эсвэл browser/screen reader шалгалт бодитоор хийгдсэн гэсэн үг биш. Эцсийн шийдвэрийг reviewer/багшийн бодит review болон хамгаалалтын дараа шинэчилнэ.
