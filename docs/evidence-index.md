# G2 болон L09–L16 — Evidence Index

## Repository

https://github.com/Regun4k/inventory-system

## Лабораторийн баримт

| Lab | Файл / код | Тайлбар |
|---|---|---|
| L09 | `docs/erd.md` | ERD, PK/FK/UNIQUE/CHECK |
| L10 | `docs/state-rules.md` | DRAFT/POSTED/REVERSED/CANCELLED |
| L11 | `docs/api-contract.md`, `docs/architecture.md` | HTTP гэрээ ба давхаргын зааг |
| L12 | `docs/js-cases.md`, `frontend/src/inventory.js` | Pure functions ба unit tests |
| L13 | `docs/usability.md`, `frontend/index.html` | Form, хайлт, accessibility |
| L14 | `docs/http-observations.md`, `frontend/src/http.js`, `frontend/test/http.test.js` | Fetch, loading/error/empty төлөв |
| L15 | `docs/design-review.md` | Data/API/UI walkthrough, зөрчлийн шалгалт |
| L16 | `docs/reviews/G2.md` | G2 хамгаалалтын асуулт ба review matrix |

## GitHub нотолгоо

- L08 PR #6: https://github.com/Regun4k/inventory-system/pull/6
- L09–L13 PR #8: https://github.com/Regun4k/inventory-system/pull/8
- L14–L16 PR #9: https://github.com/Regun4k/inventory-system/pull/9
- L14–L16 branch: https://github.com/Regun4k/inventory-system/tree/feature/lab16-async-ui-g2
- Actions: https://github.com/Regun4k/inventory-system/actions

## Төлөвийн үнэн зөв байдал

- L08 PR #6 дээр 2026-11-30-нд tuvshe1 хэрэглэгчийн COMMENTED peer review ирсэн; APPROVED биш.
- L09–L13 PR #8 нээлттэй байсан.
- L14–L16-ийн browser болон screen reader checklist бодитоор гүйцэтгэгдээгүй бол PENDING хэвээр.
- G2 багшийн үнэлгээ, хувь хүний хамгаалалт хийгдээгүй тул NOT REVIEWED.
- Static JSON fetch fixture нь FastAPI/MySQL backend биш; API гэрээ нь design contract хэвээр.
