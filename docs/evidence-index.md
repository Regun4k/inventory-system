# G1 болон L09–L13 — Evidence Index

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

## 3. GitHub нотолгоо

| Нотолгоо | Холбоос |
|---|---|
| Repository | https://github.com/Regun4k/inventory-system |
| L08 Issue | https://github.com/Regun4k/inventory-system/issues/5 |
| L08 PR #6 | https://github.com/Regun4k/inventory-system/pull/6 |
| L08 branch | https://github.com/Regun4k/inventory-system/tree/feature/lab08-g1-review |
| L09–L13 PR #8 | https://github.com/Regun4k/inventory-system/pull/8 |
| L09–L13 branch | https://github.com/Regun4k/inventory-system/tree/feature/lab13-data-api-js-ui |
| GitHub Actions | https://github.com/Regun4k/inventory-system/actions |

## 4. Бодит review ба шалгалтын төлөв

- tuvsh1 хэрэглэгч PR #6 дээр 2026-11-30-нд COMMENTED review илгээсэн. Энэ нь бодит peer feedback боловч APPROVED биш.
- Reviewer-ийн reversal-ийг давтан хийх оролдлогын санал docs/traceability.md-ийн PR-01 кейс болон backlog-д туссан.
- Багшийн оноо, хувь хүний хамгаалалт, G1 эцсийн шийдвэр одоогоор NOT REVIEWED.
- Локал Node.js 22 шалгалт: 11 PASS, 0 FAIL.
- GitHub Actions Node.js tests: run #3, commit `43bb40b20f3bbec6bc459a23cb804d99861b9259`, `completed / success` (2026-12-09); [run #3](https://github.com/Regun4k/inventory-system/actions/runs/48254386696).
- Browser keyboard болон screen reader-ийн бодит шалгалт docs/usability.md-д PENDING хэвээр.

Файл байгаа нь багшийн үнэлгээ эсвэл browser шалгалт бодитоор хийгдсэн гэсэн үг биш. Эцсийн шийдвэрийг reviewer/багшийн бодит review болон хамгаалалтын дараа шинэчилнэ.
