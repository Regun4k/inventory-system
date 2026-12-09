# L11 — Архитектурын хил ба хүсэлт боловсруулах урсгал

```text
Browser (HTML/JS)
  -> HTTP / JSON
FastAPI Router (path, query, body, status)
  -> Service (business rules, transaction boundary)
Repository (SQL queries / persistence)
  -> MySQL (FK, UNIQUE, composite PK)
```

## Давхаргын үүрэг

- **Browser/UI**: формын input, хайлт, loading/error/empty/success дүрслэл. Өгөгдлийн сангийн дүрэм шийдэхгүй.
- **Router**: HTTP method/path, request/response schema, status code.
- **Service**: SKU давхардал, үлдэгдэл хүрэлцээ, draft/post/cancel дүрэм, transaction.
- **Repository**: өгөгдөл унших/бичих, SQLAlchemy/MySQL-тэй харилцах.
- **Database**: FK, UNIQUE, composite PK зэрэг эцсийн integrity guard.

## Post document sequence

1. Router request schema-г шалгана.
2. Service document draft эсэх, мөрүүд болон нөөцийг шалгана.
3. Transaction эхлүүлнэ.
4. Баланс update + stock movement insert хийнэ.
5. Баримтын төлөвийг posted болгоно.
6. Commit; алдаа гарвал rollback ба тодорхой HTTP error буцаана.
