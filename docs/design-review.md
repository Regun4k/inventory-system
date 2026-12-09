# L15 — Зохиомжийн walkthrough ба peer review

## Data → API → UI trace

1. Product: database дахь products.sku unique → POST /products input validation → UI form SKU/name/unit.
2. Balance: (warehouse_id, product_id) composite key → GET /balances response → table-д warehouse ба quantity.
3. Receipt: document + lines draft → POST /documents/{id}/post → service transaction → movement + balance → UI success refresh.

## Нягтлах 3 зөрчил / шалгалт

- SKU ба database id-г ижил гэж үзэхгүй: SKU business identifier, id primary key.
- Quantity input нь string ирдэг: API numeric validation, frontend Number conversion; integer rule-ийг validation давхаргад мөрдөнө.
- UI-ийн error state ба empty list ялгаатай: 404/error-ийг empty array болгон хувиргахгүй.

## Peer review-ийн төлөв

L08-ийн PR #6 дээр tuvshe1 хэрэглэгч 2026-11-30-нд COMMENTED peer review бодитоор илгээсэн. Reviewer DRAFT/POSTED дүрэм болон хоёр агуулахын 0/олдсонгүй ялгааг шалгаж, reversal-ийг давтан хийх edge-case-ийг тусад нь тестлэхийг зөвлөсөн. Энэ санал PR #6-ийн docs/traceability.md PR-01 кейс болон backlog-д туссан. COMMENTED нь APPROVED гэсэн үг биш.

Энэ L15 walkthrough болон L09–L13 implementation-д зориулсан тусдаа peer review хараахан ирээгүй. Reviewer өөрөө бодитоор шалгаж санал/шийдвэрээ илгээсний дараа л энэ хэсгийг шинэчилнэ; reviewer-ийн нэр, шийдвэрийг зохиомлоор бөглөхгүй.
