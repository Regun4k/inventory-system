import { searchProducts, sortProducts, validateProduct } from "./inventory.js";

const initialProducts = [
  { id: 1, sku: "P01", name: "Дэвтэр", unit: "ширхэг", quantity: 10 },
  { id: 2, sku: "P02", name: "Бал", unit: "ширхэг", quantity: 4 },
  { id: 3, sku: "P03", name: "Цаас", unit: "боодол", quantity: 18 },
  { id: 4, sku: "P04", name: "Хавтас", unit: "ширхэг", quantity: 2 },
  { id: 5, sku: "P05", name: "Харандаа", unit: "ширхэг", quantity: 0 }
];

let products = [...initialProducts];
const tableBody = document.querySelector("#products-body");
const form = document.querySelector("#product-form");
const searchInput = document.querySelector("#search");
const message = document.querySelector("#message");
const count = document.querySelector("#product-count");

function render() {
  const visible = sortProducts(searchProducts(products, searchInput.value));
  tableBody.replaceChildren();
  visible.forEach((product) => {
    const row = document.createElement("tr");
    [product.sku, product.name, product.unit, String(product.quantity)].forEach((value) => {
      const cell = document.createElement("td");
      cell.textContent = value;
      row.append(cell);
    });
    tableBody.append(row);
  });
  count.textContent = `${visible.length} бараа`;
  document.querySelector("#empty-state").hidden = visible.length !== 0;
}

searchInput.addEventListener("input", render);
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const data = new FormData(form);
  const input = { sku: data.get("sku"), name: data.get("name"), unit: data.get("unit") };
  const error = validateProduct(input, products);
  if (error) {
    message.textContent = error;
    message.className = "error";
    return;
  }
  products = [...products, { id: Math.max(0, ...products.map((p) => p.id)) + 1, ...Object.fromEntries(Object.entries(input).map(([key, value]) => [key, String(value).trim()])), quantity: 0 }];
  form.reset();
  message.textContent = "Бараа амжилттай нэмэгдлээ.";
  message.className = "success";
  render();
});
render();
