# L14 — Асинхрон UI ба HTTP туршилт

## Хэрэгжүүлэлт

- `frontend/data/products.json` нь local HTTP server-ээр дамжин fetch хийгдэх fixture.
- `frontend/src/http.js` нь HTTP response, network failure, JSON parse failure-ийг тусдаа error class болгон ялгана.
- `frontend/src/app.js` нь loading, success, empty, error төлөвийг дүрсэлж, алдааны үед дахин ачаалах товч харуулна.
- `response.ok`-г JSON parse хийхээс өмнө шалгана. Fetch нь HTTP 404 дээр Promise reject хийхгүй байж болох тул зөвхөн try/catch ашиглахгүй.

## Туршилтын үр дүнгийн зорилт

| Кейс | Хүлээгдэх үр дүн |
|---|---|
| 200 + JSON array | Барааг хүснэгтэд харуулна |
| 200 + [] | Амжилттай хоосон төлөв |
| 404 | HTTP error төлөв; network error биш |
| Network offline | NetworkError төлөв |
| Буруу JSON | InvalidJsonError төлөв |

Unit test-үүд `frontend/test/http.test.js` файлд байна. Repository root-оос `npm test` ажиллуулна. GitHub Actions PR #9 дээр нийт 16 тест (өмнөх 11 + HTTP-ийн 5) амжилттай ажилласан: https://github.com/Regun4k/inventory-system/actions/runs/49222758875.

## Чухал хязгаарлалт

Одоогийн fixture нь static JSON файл бөгөөд FastAPI backend эсвэл production API биш. HTTP fetch-ийн урсгалыг browser дээр дадлагажуулах зориулалттай. Бодит backend холбох үед `./data/products.json` URL-ийг API base URL-аар солино; response schema нь `docs/api-contract.md`-тэй нийцэх ёстой.

## Browser-ийн гар ажиллагааны шалгалт

- [ ] `python -m http.server 8000` ажиллуулж `http://localhost:8000/frontend/` нээх.
- [ ] Loading төлөв богино хугацаанд харагдаж, дараа нь 5 бараа гарна.
- [ ] `frontend/data/products.json` файлыг түр нэр өөрчилж refresh хийхэд HTTP 404 төлөв гарна.
- [ ] Файлыг буцааж сэргээж, offline горимд refresh хийхэд network error гарна.
- [ ] JSON файлын синтаксыг түр эвдэж refresh хийхэд JSON parse error гарна.
- [ ] Хоосон array fixture туршихад error биш empty төлөв гарна.
- [ ] Retry товч алдааны дараа харагдаж, дахин ачаална.

Browser-ийн эдгээр шалгалтыг бодитоор гүйцэтгээгүй бол PASS гэж тэмдэглэхгүй.
