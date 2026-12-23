# L14 — Асинхрон UI ба HTTP туршилт

`frontend/data/products.json` fixture нь эхний L14 дадлага хэвээр (`/frontend/?source=fixture`). G2 live mode нь `/api/v1/products` руу HTTP GET/POST хийдэг. `fetchJson` нь HTTP response, network failure ба JSON parse failure-ийг өөр ангиллаар гаргана. Алдаа гарсан үед inventory хоосон гэж буруу мэдээлэхгүй, retry товч харуулна.

## 2026-12-23 бодит Chromium / Playwright шалгалт

| Кейс | Бодит үр дүн |
|---|---|
| 200 + JSON array | PASS — static fixture 5 бараа; live API мөн 5 demo бараа |
| Loading → 200 + [] | PASS — зориуд саатуулсан response; loading дараа амжилттай хоосон төлөв |
| 404 | PASS — HTTP error (network error биш), retry дараа бодит fixture сэргэсэн |
| Network failure | PASS — сүлжээний алдаа, retry дараа fixture сэргэсэн |
| Буруу JSON | PASS — parse error, retry |
| Буруу JSON shape | PASS — schema error, retry |
| Live API POST 201 | PASS — бүтээгдэхүүн өгөгдлийн санд хадгалагдсан, refresh дараа хэвээр |
| Live API 409 / 422 | PASS — давхардсан ба буруу request татгалзсан |

Fault scenarios нь browser route-оор зориуд үүсгэсэн response/abort — **UI ажиллагааны нотолгоо**, backend-интеграцын орлуулга биш. Харин live API GET/POST, persistence, агуулах шүүлт нь бодит FastAPI/SQLite холболт. [Browser report](screenshots/browser-report.json), [backend evidence](backend-evidence.md), [HTTP error screenshot](screenshots/05-http-error.png). Node unit tests: 16/16 PASS.

```bash
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
python tests/browser_e2e.py --output browser-evidence
```
