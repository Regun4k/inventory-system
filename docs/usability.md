# L13 — DOM, form ба хүртээмжтэй UI

Frontend нь барааны хүснэгт, бараа нэмэх form, хайлт, амжилт/алдааны мэдэгдэл болон empty state-тэй. Хэрэглэгчийн оруулсан утгыг хүснэгтэд `textContent` ашиглан дүрсэлнэ.

## Хэрэгжүүлсэн accessibility хамгаалалт (кодын шалгалт)

- Form control бүр харагдах label-тэй.
- Native keyboard tab order ашиглана; custom tabindex дараалал үүсгээгүй.
- `:focus-visible` indicator-той.
- Validation error нь `role="alert"`, `aria-live="assertive"` ашиглаж, алдаатай талбарыг `aria-invalid="true"` болгоод focus шилжүүлнэ.
- Амжилтын мэдэгдэл `role="status"`, хайлтын count ба empty state `aria-live="polite"` ашиглана.
- Хоосон хайлтын үр дүн болон серверээс ирсэн хоосон жагсаалтыг тусдаа мессежээр харуулна.
- DOM-д хэрэглэгчийн text-ийг HTML болгон parse хийхгүй.

Эдгээр нь кодоос шалгасан хэрэгжүүлэлтийн шинжүүд; browser дээр бодитоор ажиллуулж баталгаажуулсан гэсэн үг биш.

## Browser / keyboard шалгалтын бүртгэл

<badge>ТӨЛӨВ: PENDING</badge>

Энэ repository-д Chromium/Playwright browser run-ийн log болон screenshot evidence одоогоор байхгүй. Тиймээс доорх шалгалтуудыг PASS гэж тэмдэглээгүй.

- [ ] Frontend-ийг local HTTP server-ээр нээх.
- [ ] Tab/Shift+Tab-аар search → SKU → name → unit → submit дарааллаар шилжих.
- [ ] Focus indicator харагдаж буйг шалгах.
- [ ] Хоосон form submit хийхэд алдаа гарч, эхний дутуу талбарт focus очих.
- [ ] Давхардсан SKU-г том/жижиг үсэг үл харгалзан хориглох.
- [ ] Keyboard-оор зөв бараа нэмэхэд success мэдэгдэл болон хүснэгт шинэчлэгдэх.
- [ ] Олдохгүй хайлтад empty state гарч, хайлтыг арилгахад хүснэгт сэргэх.
- [ ] HTML шиг user input-ийг text хэлбэрээр дүрсэлж, DOM element үүсгэхгүй байх.
- [ ] Browser console-д JavaScript runtime error гарахгүй байх.
- [ ] Initial UI, validation error, successful submit гэсэн гурван төлөвийн screenshot хадгалах.

## Нэмэлт шалгалт

- [ ] Бодит screen reader (NVDA эсвэл VoiceOver)-ээр label, alert, status мессежийг шалгах.
- [ ] Өөр browser болон жижиг дэлгэцийн хэмжээтэй шалгах.

## Шалгалтыг гүйцэтгэх заавар

Repository root-оос `python -m http.server 8000` ажиллуулаад `http://localhost:8000/frontend/` нээнэ. Дээрх checklist-ийг бодитоор хийж, screenshot болон console-ийн үр дүнг `docs/screenshots/` хавтаст нэмсний дараа л холбогдох мөрүүдийг PASS болгоно.

Screen reader болон browser шалгалтыг хийгээгүй тул одоогоор PENDING хэвээр үлдээнэ.
