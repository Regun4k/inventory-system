# L12 — JavaScript өгөгдөл боловсруулах кейс

Frontend-ийн pure function-ууд frontend/src/inventory.js дотор байна.

## Функцийн гэрээ

- searchProducts(products, query) — SKU/нэрээр case-insensitive хайна; хоосон эсвэл зайтай хайлт бүх барааг шинэ array-аар буцаана; эх array-г өөрчлөхгүй.
- sortProducts(products) — нэрээр Монгол locale ашиглан эрэмбэлж, эх array-г өөрчлөхгүй.
- calculateBalance(movements, initialBalance) — эхний үлдэгдлээс хөдөлгөөнүүдийг дарааллаар тооцно. Quantity нь эерэг бүхэл тоо байна. Зарлага үлдэгдлээс их бол сөрөг дүн буцаахын оронд RangeError үүсгэнэ. Буруу direction бол TypeError үүсгэнэ.
- validateProduct(input, products) — SKU, нэр, нэгжийг шалгаж, SKU-г том/жижиг үсэг ялгалгүй давхардлыг хориглоно.

## Нэмэлт тестийн кейс

- Хайлтын хоосон string болон зөвхөн зай → бүх бараа; эх array өөрчлөгдөхгүй.
- Хайлтад тохирохгүй SKU → хоосон үр дүн.
- Давхардсан p01 ба P01 → validation error.
- Үлдэгдэл 10 + орлого 5 − зарлага 4 → 11.
- Үлдэгдэл 10 − зарлага 10 → 0.
- Эхний үлдэгдэл 5, зарлага 6 → RangeError; сөрөг үлдэгдэл үүсэхгүй.
- Quantity 0, сөрөг, бутархай, string, NaN эсвэл Infinity → татгалзана.
- Empty movement list → өгсөн initial balance хэвээр.

## Тест ажиллуулах

Repository root-оос npm test командыг ажиллуулна.

CI нь Pull Request бүр дээр энэ командыг Node.js 22 ашиглан ажиллуулна. Энэ өөрчлөлтийг локал Node.js 22 орчинд шалгахад 11 тест PASS, 0 FAIL болсон. GitHub Actions Node.js tests run #3 нь commit `43bb40b20f3bbec6bc459a23cb804d99861b9259` дээр `completed / success` болсон: https://github.com/Regun4k/inventory-system/actions/runs/48254386696.
