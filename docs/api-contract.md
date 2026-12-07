# L11 — API гэрээ (v1)

Base path: `/api/v1`. JSON request/response. Бүх error response: `{ "error": { "code": "...", "message": "...", "details": [] } }`.

| Method / path | Зорилго | Амжилт | Гол алдаа |
|---|---|---|---|
| GET /products | Барааны жагсаалт; `q` query optional | 200 + array | 422 invalid query |
| POST /products | Бараа үүсгэх | 201 + product | 409 SKU_EXISTS, 422 validation |
| GET /warehouses | Агуулахын жагсаалт | 200 + array | 422 invalid query |
| GET /balances | Агуулахын үлдэгдэл; warehouse_id optional | 200 + array | 404 warehouse, 422 query |
| POST /documents | Draft баримт үүсгэх | 201 + document | 409 duplicate number, 422 |
| POST /documents/{id}/post | Баримт батлах | 200 + posted document | 404 document, 409 state/stock conflict, 422 |

## Schema жишээ

Product request: `{ "sku":"P01", "name":"Дэвтэр", "unit":"pcs" }`

Product response: `{ "id":1, "sku":"P01", "name":"Дэвтэр", "unit":"pcs" }`

Document request: `{ "document_no":"IN-001", "type":"receipt", "warehouse_id":1, "document_date":"2026-12-07", "lines":[{"product_id":1,"quantity":10}] }`

Document status values: `draft | posted | cancelled`. Receipt/issue type нь movement direction-ийг тодорхойлно.

## Status-ийн утга

- 200: унших эсвэл амжилттай post.
- 201: шинэ resource үүссэн.
- 404: хүссэн resource байхгүй.
- 409: unique/state/stock-ийн бизнесийн зөрчил.
- 422: оролтын schema/validation алдаа.

HTTP 200 дээр business error-ийг нуухгүй. Frontend status болон error.code-ийг тусад нь уншина.
