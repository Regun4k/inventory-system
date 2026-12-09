# L13 — DOM, form ба хүртээмжтэй UI

Frontend нь барааны хүснэгт, бараа нэмэх form, хайлт, амжилт/алдааны мэдэгдэл болон хайлтын empty state-тэй. Хэрэглэгчийн оруулсан утгыг хүснэгтэд textContent ашиглан дүрсэлнэ.

## Хэрэгжүүлсэн accessibility хамгаалалт

- Form control бүр харагдах label-тэй.
- Native keyboard tab order ашиглана; custom tabindex дараалал үүсгээгүй.
- :focus-visible indicator-той.
- Validation error нь role="alert", aria-live="assertive" ашиглаж, алдаатай талбарыг aria-invalid="true" болгоод focus шилжүүлнэ.
- Амжилтын мэдэгдэл role="status", хайлтын count ба empty state aria-live="polite" ашиглана.
- Хоосон хайлтын үр дүн болон бараа байхгүй анхны жагсаалтыг алдаатай төлөвтэй хутгахгүй.
- DOM-д хэрэглэгчийн text-ийг HTML болгон parse хийхгүй.

## Browser шалгалтын checklist

- [ ] Tab/Shift+Tab-аар хайлт, SKU, нэр, нэгж, нэмэх товч руу дарааллаар шилжинэ.
- [ ] Keyboard-аар form submit хийж болно; focus indicator харагдана.
- [ ] Хоосон form submit хийхэд алдааны мэдэгдэл гарч, эхний дутуу талбарт focus очно.
- [ ] Давхардсан SKU-г том/жижиг үсгийн ялгаагүй хориглож, SKU талбарт focus буцаана.
- [ ] Зөв бараа нэмэхэд success мэдэгдэл гарч хүснэгт шинэчлэгдэнэ.
- [ ] Олдохгүй хайлтад empty state гарч; хайлтыг арилгахад хүснэгт буцаж харагдана.
- [ ] Барааны нэрэнд HTML шиг текст оруулахад DOM element үүсэхгүй, текст хэвээр харагдана.
- [ ] Screen reader ашиглан label, alert, status мессежийг шалгана.

## Шалгалтын үр дүнгийн бүртгэл

- Node.js unit tests: 11 PASS, 0 FAIL (локал Node.js 22).
- Browser-ийн keyboard болон визуал шалгалт: PENDING — browser session-ийг найдвартай ажиллуулж баталгаажуулж чадаагүй.
- Screen reader шалгалт: PENDING — бодит туслах технологиор шалгаагүй.

Дээрх checklist-ийн бүх нүдийг бодитоор шалгаж байж browser accessibility-г бүрэн баталгаажсан гэж тэмдэглэнэ.
