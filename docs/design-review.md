# L15 — Зохиомжийн walkthrough ба peer review

## Data → API → UI trace

1. Product: database дахь products.sku unique → POST /products input validation → UI form SKU/name/unit.
2. Balance: (warehouse_id, product_id) composite key → GET /balances response → table-д warehouse ба quantity.
3. Receipt: document + lines draft → POST /documents/{id}/post → service transaction → movement + balance → UI success refresh.

## Нягтлах 3 зөрчил / шалгалт

- SKU ба database id-г ижил гэж үзэхгүй: SKU business identifier, id primary key.
- Quantity input нь string ирдэг: API numeric validation, frontend Number conversion.
- UI-ийн error state ба empty list ялгаатай: 404/error-ийг empty array болгон хувиргахгүй.

Peer review-ийг бодит peer feedback авсны дараа reviewer, date, comments, resolution-оор бөглөнө. Одоогоор peer review хийсэн гэж тэмдэглээгүй.
