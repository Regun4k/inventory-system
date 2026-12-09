# L14 — HTTP туршилтын тэмдэглэл / хийх шалгалт

L14 нь дараагийн лаборатори боловч L11 API гэрээтэй уялдуулах test plan.

| Туршилт | Хүлээгдэх ажиглалт |
|---|---|
| Valid JSON + 200 | response.ok true, JSON render |
| Empty array | empty state; error биш |
| 404 response | fetch promise reject болох албагүй; response.ok false/status 404 |
| Network offline | fetch network error throw/reject |
| Invalid JSON body | response.json() parse error; HTTP status-аас тусдаа |

**Статус:** Энэ repository-д backend endpoint одоогоор холбогдоогүй; дээрх нь турших төлөвлөгөө, runtime нотолгоо биш.
