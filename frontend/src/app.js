import { searchProducts, sortProducts, validateProduct } from "./inventory.js";
import { fetchJson, HttpResponseError, InvalidJsonError, NetworkError } from "./http.js";

let products = [];
const tableBody = document.querySelector("#products-body");
const form = document.querySelector("#product-form");
const searchInput = document.querySelector("#search");
const message = document.querySelector("#message");
const count = document.querySelector("#product-count");
const emptyState = document.querySelector("#empty-state");
const loadState = document.querySelector("#load-state");
const retryButton = document.querySelector("#retry-load");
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
  emptyState.textContent = products.length === 0
    ? "Одоогоор бараа бүртгэгдээгүй байна."
    : "Хайлтад тохирох бараа олдсонгүй.";
  emptyState.hidden = visible.length !== 0;
}

function setLoadState(text, type = "loading") {
  loadState.textContent = text;
  loadState.className = type;
  loadState.setAttribute("role", type === "error" ? "alert" : "status");
  loadState.setAttribute("aria-live", type === "error" ? "assertive" : "polite");
  retryButton.hidden = type !== "error";
}

async function loadProducts() {
  setLoadState("Барааны мэдээлэл ачаалж байна…");
  retryButton.hidden = true;
  try {
    const data = await fetchJson("./data/products.json");
    if (!Array.isArray(data)) {
      throw new InvalidJsonError("API response нь барааны жагсаалт байх ёстой.");
    }
    const valid = data.every((item) =>
      item && typeof item.sku === "string" &&
      typeof item.name === "string" &&
      typeof item.unit === "string" &&
      Number.isSafeInteger(item.quantity) && item.quantity >= 0
    );
    if (!valid) {
      throw new InvalidJsonError("Барааны JSON өгөгдлийн бүтэц буруу байна.");
    }
    products = data.map((item, index) => ({ id: index + 1, ...item }));
    render();
    setLoadState(
      products.length === 0
        ? "Серверээс өгөгдөл амжилттай ирсэн боловч жагсаалт хоосон байна."
        : "Өгөгдөл амжилттай ачаалагдлаа.",
      "success"
    );
  } catch (error) {
    products = [];
    render();
    if (error instanceof HttpResponseError) {
      setLoadState(`HTTP алдаа: ${error.status}. Сервер хүсэлтийг амжилттай биелүүлсэнгүй.`, "error");
    } else if (error instanceof InvalidJsonError) {
      setLoadState("JSON алдаа: серверээс ирсэн өгөгдлийг унших боломжгүй байна.", "error");
    } else if (error instanceof NetworkError) {
      setLoadState("Сүлжээний алдаа: серверт холбогдож чадсангүй. Холболтоо шалгаад дахин оролдоно уу.", "error");
    } else {
      setLoadState("Өгөгдөл боловсруулахад алдаа гарлаа.", "error");
    }
  }
}

searchInput.addEventListener("input", render);
retryButton.addEventListener("click", loadProducts);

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
loadProducts();
