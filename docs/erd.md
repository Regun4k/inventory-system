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
  DOCUMENT_LINES ||--o{ STOCK_MOVEMENTS : creates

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
    decimal quantity
  }
  DOCUMENTS {
    int id PK
    string document_no UK
    string type
    string status
    date document_date
  }
  DOCUMENT_LINES {
    int id PK
    int document_id FK
    int product_id FK
    decimal quantity
  }
  STOCK_MOVEMENTS {
    int id PK
    int document_line_id FK
    int warehouse_id FK
    int product_id FK
    string direction
    decimal quantity
  }
```

## Хүснэгтийн үүрэг

- **Products**: SKU, нэр, нэгж зэрэг агуулах солигдоход өөрчлөгдөхгүй барааны мэдээлэл.
- **Warehouses**: агуулахын лавлах мэдээлэл.
- **Balances**: агуулах + бараа хосын одоогийн үлдэгдэл.
- **Documents / Document_lines**: баримтын толгой болон мөрийг салгаж хадгална.
- **Stock_movements**: баталсан баримтаас үүссэн орлого/зарлагын хөдөлгөөний журнал.

## Түлхүүр ба хязгаарлалт

- `products.sku` — UNIQUE; нэг SKU нэг л барааг заана.
- `balances` — PRIMARY KEY (`warehouse_id, product_id`); нэг бараа олон агуулахад байж болох ч нэг хос давхардахгүй.
- `balances.warehouse_id` болон `product_id` — FK; байхгүй агуулах/барааны balance үүсгэхгүй.
- Тоо хэмжээг DECIMAL-аар загварчилж, сөрөг үлдэгдэл үүсэхийг бизнес дүрмээр хориглоно.

## Баталгаажуулах кейс

P01 бараа A агуулахад 10, B агуулахад 2 байж болно. A/P01 хосыг хоёр удаа insert хийхэд composite key зөрчил гарах ёстой.
