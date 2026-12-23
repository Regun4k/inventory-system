# L13 — DOM, form ба хүртээмжтэй UI

Frontend нь барааны хүснэгт, бараа нэмэх form, хайлт, агуулахын шүүлт, амжилт/алдааны мэдэгдэлтэй. Хэрэглэгчийн оруулсан утгыг `textContent` ашиглан дүрсэлнэ. G2 засвар нь FastAPI-д бодитоор хадгална.

## Browser / keyboard шалгалт (2026-12-23)

**PASS — бодит Chromium 158.0.8127.0 + Playwright, FastAPI/SQLite.** [Автомат шалгах код](../tests/browser_e2e.py), [бодит report](screenshots/browser-report.json).

- [x] Frontend-ийг FastAPI HTTP server-ээр нээж бодит API-аас 5 бараа авсан.
- [x] Tab/Shift+Tab-аар search → SKU → name → unit → submit дарааллаар шилжсэн.
- [x] Keyboard focus indicator-ийн outline шалгасан.
- [x] Хоосон form submit хийхэд role=alert, aria-invalid=true болон SKU focus шалгасан.
- [x] Давхардсан SKU-г том/жижиг үсэг үл харгалзан хориглосон.
- [x] Keyboard-оор зөв бараа нэмэхэд role=status, success мэдэгдэл болон хүснэгт шинэчлэгдсэн; refresh хийсний дараа бараа хадгалагдсан хэвээр.
- [x] Олдохгүй хайлтад empty state, хайлтыг арилгахад хүснэгт сэргэснийг шалгасан.
- [x] HTML шиг user input-ийг text хэлбэрээр дүрсэлж, DOM element үүсгээгүй.
- [x] Uncaught JS page error гараагүй; зориуд үүсгэсэн HTTP/network алдааны console мөрүүд report-д тусдаа тэмдэглэгдсэн.
- [x] 390×844 viewport-д live UI харагдсан.
- [x] Chromium accessibility tree дээр нэртэй form control болон validation alert байсныг баталсан.
- [x] Дэлгэцийн бодит зураг хадгалсан.

| Нотолгоо | Бодитоор харуулах зүйл |
|---|---|
| [01 Initial](screenshots/01-initial.png) | Live API-аас ачаалсан эхний 5 бараа |
| [02 Validation](screenshots/02-validation.png) | Хоосон form, анхааруулга, focus |
| [03 Success](screenshots/03-success.png) | Бодит POST, 6 бараа, success |
| [04 Warehouse B](screenshots/04-warehouse-b.png) | B агуулах P01=2, шинэ бараа=0 |
| [05 HTTP error](screenshots/05-http-error.png) | L14 зохиомол 404 response, retry товч |

## Хязгаарлалт

- NVDA/VoiceOver зэрэг **бодит screen reader** дээр дуугаар зарлах үйлдэл тусдаа PENDING; Chromium accessibility tree нь screen reader-ийн оронд PASS биш.
- Бусад browser (Firefox/Safari) дээр тусдаа тест хийгээгүй.
- [MySQL/CI болон ажиллуулах дэлгэрэнгүй](backend-evidence.md).
