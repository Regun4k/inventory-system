# L11 — Архитектурын хил ба хүсэлт боловсруулах урсгал

```text
Browser (HTML/JS)
  -> HTTP / JSON
FastAPI Router (path, query, body, status)
  -> Transaction boundary → Service (business rules)
SQLAlchemy ORM (SQL queries / persistence)
  -> MySQL / SQLite (FK, UNIQUE, composite PK)
```

## Давхаргын үүрэг

- **Browser/UI**: формын input, хайлт, loading/error/empty/success дүрслэл. Өгөгдлийн сангийн дүрэм шийдэхгүй.
- **Router**: HTTP method/path, request/response schema, status code.
- **Service**: SKU давхардал, үлдэгдэл хүрэлцээ, draft/post/cancel дүрэм, transaction.
- **Persistence**: SQLAlchemy models/session ашиглан өгөгдөл уншиж бичнэ; сургалтын энэ хувилбарт query нь service дотор, тусдаа repository class үүсгээгүй.
- **Database**: FK, UNIQUE, composite PK зэрэг эцсийн integrity guard.

## Post document sequence

1. Router request schema-г шалгана.
2. Router нэг transaction эхлүүлнэ.
3. Service document болон warehouse/balance мөрийг lock хийж draft, мөрүүд, нөөцийг шалгана.
4. Баланс update + stock movement insert хийнэ.
5. Баримтын төлөвийг posted болгоно.
6. Commit; алдаа гарвал rollback ба тодорхой HTTP error буцаана.
