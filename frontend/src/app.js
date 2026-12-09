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
const emptyState = document.querySelector("#empty-state");
const fieldNames = ["sku", "name", "unit"];

function showMessage(text, type) {
  message.textContent = text;
  message.className = type;
  message.setAttribute("role", type === "error" ? "alert" : "status");
  message.setAttribute("aria-live", type === "error" ? "assertive" : "polite");
}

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

  count.textContent = String(visible.length) + " бараа";
  emptyState.hidden = visible.length !== 0;
}

searchInput.addEventListener("input", render);

for (const fieldName of fieldNames) {
  form.elements.namedItem(fieldName).addEventListener("input", (event) => {
    event.currentTarget.removeAttribute("aria-invalid");
    if (message.classList.contains("error")) {
      showMessage("", "status");
    }
  });
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const data = new FormData(form);
  const input = {
    sku: data.get("sku"),
    name: data.get("name"),
    unit: data.get("unit")
  };

  for (const fieldName of fieldNames) {
    form.elements.namedItem(fieldName).removeAttribute("aria-invalid");
  }

  const error = validateProduct(input, products);
  if (error) {
    const missingField = fieldNames.find((fieldName) =>
      !String(input[fieldName] ?? "").trim()
    );
    const invalidField = form.elements.namedItem(missingField ?? "sku");
    invalidField.setAttribute("aria-invalid", "true");
    showMessage(error, "error");
    invalidField.focus();
    return;
  }

  const normalized = Object.fromEntries(
    Object.entries(input).map(([key, value]) => [key, String(value).trim()])
  );
  products = [
    ...products,
    {
      id: Math.max(0, ...products.map((product) => product.id)) + 1,
      ...normalized,
      quantity: 0
    }
  ];

  form.reset();
  showMessage("Бараа амжилттай нэмэгдлээ.", "success");
  render();
});

render();
