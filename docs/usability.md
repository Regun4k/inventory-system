# L13 — DOM, form ба хүртээмжтэй UI

Frontend нь барааны хүснэгт, бараа нэмэх form, хайлт, амжилт/алдааны мэдэгдэл болон empty state-тэй. Хэрэглэгчийн оруулсан утгыг хүснэгтэд `textContent` ашиглан дүрсэлнэ.

## Хэрэгжүүлсэн accessibility хамгаалалт

- Form control бүр харагдах label-тэй.
- Native keyboard tab order ашиглана; custom tabindex дараалал үүсгээгүй.
- `:focus-visible` indicator-той.
- Validation error нь `role="alert"`, `aria-live="assertive"` ашиглаж, алдаатай талбарыг `aria-invalid="true"` болгоод focus шилжүүлнэ.
- Амжилтын мэдэгдэл `role="status"`, хайлтын count ба empty state `aria-live="polite"` ашиглана.
- Хоосон хайлтын үр дүн болон серверээс ирсэн хоосон жагсаалтыг тусдаа мессежээр харуулна.
- DOM-д хэрэглэгчийн text-ийг HTML болгон parse хийхгүй.

## Browser / keyboard шалгалтын бодит үр дүн

Chromium headless дээр Playwright ашиглан UI-г ачаалж дараах шалгалтуудыг хийв. Fetch өгөгдлийг JSON fixture-ээр stub хийсэн; HTTP алдааны ангиллыг Node unit test-ээр тусад нь шалгасан.

| Шалгалт | Үр дүн |
|---|---|
| Tab дараалал: search → SKU → name → unit → submit | PASS |
| Keyboard focus indicator | PASS |
| Хоосон form submit, эхний invalid талбарт focus | PASS |
| Давхардсан SKU-г том/жижиг үсэг үл харгалзан хориглох | PASS |
| Keyboard-оор зөв бараа нэмэх | PASS |
| Хайлтын empty state болон хайлтыг арилгаж сэргээх | PASS |
| HTML шиг user input-ийг text хэлбэрээр дүрслэх, DOM element үүсгэхгүй байх | PASS |
| Browser JavaScript runtime error | 0 |

Screenshot evidence: [docs/screenshots/ui-keyboard-evidence.webp](./screenshots/ui-keyboard-evidence.webp) — initial UI, validation error, successful keyboard submit гэсэн 3 төлөв.

## Нэмэлт шалгах зүйл

- [ ] Бодит screen reader (NVDA эсвэл VoiceOver)-ээр label, alert, status мессежийг шалгах.
- [ ] Хэрэглэгчийн өөрийн компьютер дээр өөр browser/дэлгэцийн хэмжээтэй шалгах.

Screen reader болон өөр төхөөрөмжийн шалгалтыг гүйцэтгээгүй тул эдгээрийг PENDING хэвээр үлдээнэ.
