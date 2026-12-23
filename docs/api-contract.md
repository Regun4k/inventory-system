# L11 — API гэрээ (v1)

Base path: /api/v1. JSON request/response. Бүх error response нь error.code, error.message, error.details талбартай байна.

| Method / path | Зорилго | Амжилт | Гол алдаа |
|---|---|---|---|
| GET /products | Барааны жагсаалт; q, warehouse_id optional | 200 + array | 422 invalid query |
| POST /products | Бараа үүсгэх | 201 + product | 409 SKU_EXISTS, 422 validation |
| GET /warehouses | Агуулахын жагсаалт | 200 + array | 422 invalid query |
| GET /balances | Агуулахын үлдэгдэл; warehouse_id optional | 200 + array | 404 warehouse, 422 query |
| POST /documents | DRAFT баримт үүсгэх | 201 + document | 409 duplicate number, 422 validation |
| POST /documents/{id}/post | DRAFT баримт батлах | 200 + POSTED document | 404 document, 409 state/stock conflict, 422 validation |
| GET /documents/{id} | Баримтын төлөв, мөрүүд | 200 | 404 |
| POST /documents/{id}/cancel | DRAFT баримтыг цуцлах | 200 | 404, 409 |
| GET /movements | Батлагдсан хөдөлгөөний түүх, warehouse_id/product_id optional | 200 + array | 404, 422 |
| POST /documents/{id}/reverse | POSTED баримтыг нэг удаа reversal хийх | 201 + reversal document; эх баримт REVERSED | 404 document, 409 not-posted/already-reversed, 422 validation |

## Schema жишээ

Product request: { "sku": "P01", "name": "Дэвтэр", "unit": "pcs" }

Document request: { "document_no": "IN-001", "type": "receipt", "warehouse_id": 1, "document_date": "2026-12-09", "lines": [{ "product_id": 1, "quantity": 10 }] }

Quantity нь JSON integer бөгөөд 0-ээс их байна. Бутархай, 0, сөрөг болон тоо биш утгыг 422 validation error-оор татгалзана. Зарлага үлдэгдлээс их бол 409 INSUFFICIENT_STOCK буцааж, нэг ч balance/movement өөрчлөхгүй.

## Document status

Хадгалах утгууд: draft | posted | reversed | cancelled.

- draft: үлдэгдэлд нөлөөлөхгүй; засах боломжтой.
- posted: хөдөлгөөн нэг удаа бүртгэгдсэн; шууд засах/устгахгүй.
- reversed: эх POSTED баримтын хөдөлгөөн нэг reversal-аар буцаагдсан.
- cancelled: зөвхөн DRAFT үед цуцлагдсан.

POST /documents/{id}/post нь POSTED эсвэл REVERSED баримтыг дахин батлахгүй. POST /documents/{id}/reverse нь зөвхөн POSTED эх баримтад ажиллаж, нэг удаа л reversal үүсгэнэ.

## HTTP status-ийн утга

- 200: унших эсвэл амжилттай post.
- 201: шинэ resource (product/document/reversal) үүссэн.
- 404: хүссэн resource байхгүй.
- 409: unique/state/stock-ийн бизнесийн зөрчил.
- 422: request schema эсвэл field validation алдаа.

HTTP 200 дээр business error-ийг нуухгүй. Frontend status болон error.code-ийг тусад нь уншина.

## Бодит хэрэгжилт (G2 засвар)

FastAPI router нь `backend/main.py`, SQLAlchemy model `backend/models.py`, transaction/business logic `backend/service.py` файлд байна. GET /products нь id, sku, name, unit, quantity (бүх агуулахын нийлбэр эсвэл сонгосон агуулахын тоо) буцаана. Бүртгэлгүй balance-г 0 гэж тооцно. POST /products 201-ийн дараа UI дахин GET хийж хадгалагдсан барааг харуулна. `REV-` prefix-ийг системийн буцаалтын дугаарт нөөцөлсөн. Swagger: /docs.
