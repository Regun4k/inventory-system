# L09 — Агуулахын өгөгдлийн загвар

## ERD (логик загвар)

```mermaid
erDiagram
  PRODUCTS ||--o{ BALANCES : has
  WAREHOUSES ||--o{ BALANCES : stores
  PRODUCTS ||--o{ DOCUMENT_LINES : referenced
  DOCUMENTS ||--|{ DOCUMENT_LINES : contains
  PRODUCTS ||--o{ STOCK_MOVEMENTS : tracks
  WAREHOUSES ||--o{ STOCK_MOVEMENTS : location
  DOCUMENT_LINES ||--o| STOCK_MOVEMENTS : creates
  DOCUMENTS ||--o| DOCUMENTS : reversed_by

  PRODUCTS {
    int id PK
    string sku UK
    string name
    string unit
  }
  WAREHOUSES {
    int id PK
    string code UK
    string name
  }
  BALANCES {
    int warehouse_id PK,FK
    int product_id PK,FK
    int quantity
  }
  DOCUMENTS {
    int id PK
    string document_no UK
    string type
    string status
    date document_date
    int reversal_of_document_id FK,UK
  }
  DOCUMENT_LINES {
    int id PK
    int document_id FK
    int product_id FK
    int warehouse_id FK
    int quantity
  }
  STOCK_MOVEMENTS {
    int id PK
    int document_line_id FK,UK
    int warehouse_id FK
    int product_id FK
    string direction
    int quantity
  }
```

## Хүснэгтийн үүрэг

- Products: SKU, нэр, нэгж зэрэг барааны лавлах мэдээлэл.
- Warehouses: агуулахын код, нэр зэрэг лавлах мэдээлэл.
- Balances: агуулах + бараа хосын одоогийн үлдэгдэл.
- Documents / Document Lines: баримтын толгой болон мөрийг салгаж хадгална.
- Stock Movements: баталсан орлого, зарлага, reversal хөдөлгөөний журнал.

## Түлхүүр ба хязгаарлалт

- products.sku болон warehouses.code — UNIQUE.
- balances — PRIMARY KEY (warehouse_id, product_id); нэг бараа олон агуулахад байж болох ч нэг хос давхардахгүй.
- balances.warehouse_id, balances.product_id — FK; байхгүй агуулах/барааны balance үүсгэхгүй.
- documents.reversal_of_document_id — nullable FK + UNIQUE; нэг эх баримтад хамгийн ихдээ нэг reversal баримт холбогдоно. Reversal биш баримтад NULL байна.
- stock_movements.document_line_id — UNIQUE; нэг батлагдсан мөрөөс movement давхар үүсэхээс хамгаална.
- balances.quantity — бүхэл тоо, CHECK (quantity >= 0).
- document_lines.quantity, stock_movements.quantity — бүхэл тоо, CHECK (quantity > 0).
- Баримтын статусын зөвшөөрөгдөх утга: draft, posted, reversed, cancelled.

## Баталгаажуулах кейс

P01 бараа A агуулахад 10, B агуулахад 2 байж болно. A/P01 хосыг хоёр удаа insert хийхэд composite key зөрчил гарна. A агуулахын үлдэгдэл 3 байхад 4 ширхэг зарлага батлахад Service transaction-ийг rollback хийж, сөрөг үлдэгдэл үүсгэхгүй.
