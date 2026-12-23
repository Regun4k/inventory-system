# L15 — Зохиомжийн walkthrough ба нөхөн ажил

## Data → API → Service → UI урсгал

1. **Бараа:** `products.sku` нь UNIQUE business identifier; `products.id` нь PK. `POST /products` нь SKU/name/unit input авч, 201 эсвэл 409/422 буцаана. UI form нь ижил талбаруудыг харуулна.
2. **Үлдэгдэл:** `balances` composite PK нь `(warehouse_id, product_id)`. `GET /balances` нь warehouse/product/quantity-г буцааж, UI агуулах тус бүрээр ялгана.
3. **Орлого:** DRAFT document + lines → POST document → Service validation → transaction → stock movement + balance update → commit → UI refresh.
4. **Зарлага:** Service эхлээд үлдэгдэл хүрэлцэх эсэхийг шалгана. 409 INSUFFICIENT_STOCK үед transaction rollback хийж, UI error харуулна.
5. **Буцаалт:** POSTED баримтыг шууд засахгүй; reversal endpoint нэг л удаа эсрэг хөдөлгөөн үүсгэнэ.

## Гурван зөрчил ба шийдэл

| Болзошгүй зөрчил | Яагаад асуудал вэ? | Шалгах/шийдэх арга |
|---|---|---|
| SKU-г database id гэж үзэх | Бизнес код ба PK-ийн үүрэг холилдоно | API-д product_id FK, UI-д SKU display |
| Quantity нь form-оос string ирэх | "10" болон 10 төрөл өөр | Boundary дээр бүхэл тоо болгон validate; 0, negative, decimal reject |
| 404 болон хоосон жагсаалтыг адилтгах | Олдоогүй resource нь амжилттай empty collection биш | HTTP status, JSON body, empty array-г тусад нь дүрслэх |

## Нөхөн дадлагын кейс

- Шинэ агуулах B нэмэхэд Products хүснэгтэд шинэ мөр нэмэхгүй; Warehouses-д нэг мөр нэмнэ.
- B агуулахад P01 бараа анх орж ирэхэд `balances(B, P01)` мөр үүснэ; A агуулахын balance өөрчлөгдөхгүй.
- B/P01 үлдэгдэл 0 байхад 1 ширхэг зарлага хийхэд 409; balance 0 хэвээр.
- API нь `quantity: "5"` string авбал 422; зөв integer 5-г хүлээн авна.

## Review-ийн төлөв

L08 PR #6 дээр 2026-11-30-нд ирсэн peer review нь COMMENTED байсан. Энэ нь L15-ийн одоогийн өөрчлөлтийг peer шалгасан гэсэн үг биш. L15-ийн шинэ peer review ирээгүй тул NOT REVIEWED хэвээр.

## G2 бодит хэрэгжилтийн нотолгоо (2026-12-23)

Browser → FastAPI → SQLAlchemy → SQLite дээр бараа нэмэх, refresh дараа хадгалагдсан эсэх, агуулах шүүлт болон 409/422 шалгасан. Баримтын stock transaction, хоёр агуулахын 10/2 кейс, давтан post/reversal, бүх мөрийн rollback нь API integration tests-д бодитоор шалгагдсан. Баримтын UI нь дараагийн шат бөгөөд Swagger-ээр API-г үзүүлнэ. Дэлгэрэнгүй: [backend evidence](backend-evidence.md), [browser report](screenshots/browser-report.json).
