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
| L08 | reviews/G1.md, reviews/peer-review.md | G1 баримт ба 2026-11-30-ны бодит COMMENTED peer review |
| L09 | erd.md | ERD, PK/FK/UNIQUE/CHECK |
| L10 | state-rules.md | DRAFT/POSTED/REVERSED/CANCELLED дүрэм |
| L11 | api-contract.md, architecture.md | API гэрээ ба давхаргын зааг |
| L12 | js-cases.md, frontend/test/inventory.test.js | Pure functions ба Node tests |
| L13 | usability.md, frontend/index.html | Form, хайлт, accessibility checklist |
| L14 | http-observations.md, frontend/src/http.js, frontend/test/http.test.js | Fetch, loading/error/empty төлөв |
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

- tuvsh1 хэрэглэгч PR #6 дээр 2026-11-30-нд COMMENTED review илгээсэн. Энэ нь бодит peer feedback боловч APPROVED биш.
- Reviewer-ийн reversal-ийг давтан хийх оролдлогын санал docs/traceability.md-ийн PR-01 кейс болон backlog-д туссан.
- Багшийн оноо, хувь хүний хамгаалалт, G1/G2 эцсийн шийдвэр одоогоор NOT REVIEWED.
- L12 unit tests: 11 PASS, 0 FAIL (Node.js 22).
- L14 HTTP unit tests: 5 PASS, 0 FAIL.
- L14–L16 нийлбэр unit tests: 16 PASS, 0 FAIL; GitHub Actions run #9: https://github.com/Regun4k/inventory-system/actions/runs/49222758875.
- Chromium keyboard/browser шалгалт: Tab дараалал, focus indicator, empty/duplicate validation focus, keyboard submit, search empty/restore, textContent XSS safety — PASS. Дэлгэрэнгүй: docs/usability.md болон docs/screenshots/ui-keyboard-evidence.webp.
- Screen reader шалгалт: PENDING — бодит туслах технологиор шалгаагүй.

Файл байгаа нь багшийн үнэлгээ эсвэл screen reader шалгалт бодитоор хийгдсэн гэсэн үг биш. Эцсийн шийдвэрийг reviewer/багшийн бодит review болон хамгаалалтын дараа шинэчилнэ.
