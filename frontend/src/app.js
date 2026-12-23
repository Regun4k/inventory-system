import { searchProducts, sortProducts, validateProduct } from "./inventory.js";
import { fetchJson, HttpResponseError, InvalidJsonError, NetworkError } from "./http.js";

const fixtureMode = new URLSearchParams(location.search).get("source") === "fixture";
let products = [];
let loadPhase = "loading";
let loadVersion = 0;
const tableBody = document.querySelector("#products-body");
const form = document.querySelector("#product-form");
const submitButton = form.querySelector("button[type=submit]");
const searchInput = document.querySelector("#search");
const message = document.querySelector("#message");
const count = document.querySelector("#product-count");
const emptyState = document.querySelector("#empty-state");
const loadState = document.querySelector("#load-state");
const retryButton = document.querySelector("#retry-load");
const warehouseSelect = document.querySelector("#warehouse");
const fieldNames = ["sku", "name", "unit"];
document.querySelector("#data-source").textContent = fixtureMode
  ? "L14 дадлага: static JSON (шинэ бараа түр хадгалагдана)"
  : "G2: FastAPI + өгөгдлийн сан (бараа хадгалагдана)";

function showMessage(text, type) {
  message.textContent = text;
  message.className = type;
  message.setAttribute("role", type === "error" ? "alert" : "status");
  message.setAttribute("aria-live", type === "error" ? "assertive" : "polite");
}

function render() {
  const visible = sortProducts(searchProducts(products, searchInput.value));
  tableBody.replaceChildren();
  for (const product of visible) {
    const row = document.createElement("tr");
    for (const value of [product.sku, product.name, product.unit, String(product.quantity)]) {
      const cell = document.createElement("td");
      cell.textContent = value;
      row.append(cell);
    }
    tableBody.append(row);
  }

  count.textContent = loadPhase === "success" ? String(visible.length) + " бараа" : "—";
  emptyState.textContent = products.length === 0
    ? "Одоогоор бараа бүртгэгдээгүй байна."
    : "Хайлтад тохирох бараа олдсонгүй.";
  // A failed or pending load does not establish an empty inventory.
  emptyState.hidden = loadPhase !== "success" || visible.length !== 0;
}

function setLoadState(text, type = "loading") {
  loadPhase = type;
  loadState.textContent = text;
  loadState.className = type;
  loadState.setAttribute("role", type === "error" ? "alert" : "status");
  loadState.setAttribute("aria-live", type === "error" ? "assertive" : "polite");
  retryButton.hidden = type !== "error";
  render();
}

function productUrl() {
  if (fixtureMode) return "./data/products.json";
  const id = warehouseSelect.value;
  return "/api/v1/products" + (id ? "?warehouse_id=" + encodeURIComponent(id) : "");
}

async function loadProducts() {
  const version = ++loadVersion;
  products = [];
  setLoadState("Барааны мэдээлэл ачаалж байна…");
  try {
    const data = await fetchJson(productUrl());
    if (!Array.isArray(data) || !data.every((item) =>
      item && typeof item.sku === "string" &&
      typeof item.name === "string" &&
      typeof item.unit === "string" &&
      Number.isSafeInteger(item.quantity) && item.quantity >= 0
    )) throw new InvalidJsonError("Барааны JSON өгөгдлийн бүтэц буруу байна.");
    if (version !== loadVersion) return;
    products = data.map((item, index) => ({ id: index + 1, ...item }));
    setLoadState(products.length === 0
      ? "Серверээс өгөгдөл амжилттай ирсэн боловч жагсаалт хоосон байна."
      : "Өгөгдөл амжилттай ачаалагдлаа.", "success");
  } catch (error) {
    if (version !== loadVersion) return;
    products = [];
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

async function loadWarehouses() {
  if (fixtureMode) return;
  try {
    const warehouses = await fetchJson("/api/v1/warehouses");
    if (!Array.isArray(warehouses)) return;
    for (const w of warehouses) {
      const option = document.createElement("option");
      option.value = String(w.id);
      option.textContent = w.name;
      warehouseSelect.append(option);
    }
    document.querySelector("#warehouse-filter").hidden = false;
  } catch {
    // Product loading and retry stay available even if warehouse lookup fails.
  }
}

searchInput.addEventListener("input", render);
retryButton.addEventListener("click", loadProducts);
warehouseSelect.addEventListener("change", loadProducts);

for (const fieldName of fieldNames) {
  form.elements.namedItem(fieldName).addEventListener("input", (event) => {
    event.currentTarget.removeAttribute("aria-invalid");
    if (message.classList.contains("error")) showMessage("", "status");
  });
}

function fieldError(field, text) {
  const input = form.elements.namedItem(field);
  input.setAttribute("aria-invalid", "true");
  showMessage(text, "error");
  input.focus();
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (submitButton.disabled) return;
  const data = new FormData(form);
  const input = Object.fromEntries(fieldNames.map(name => [name, String(data.get(name) ?? "").trim()]));
  for (const field of fieldNames) form.elements.namedItem(field).removeAttribute("aria-invalid");

  const error = validateProduct(input, products);
  if (error) {
    fieldError(fieldNames.find(name => !input[name]) ?? "sku", error);
    return;
  }

  if (fixtureMode) {
    products = [...products, { id: Math.max(0, ...products.map(p => p.id)) + 1, ...input, quantity: 0 }];
    form.reset();
    showMessage("Бараа амжилттай нэмэгдлээ.", "success");
    render();
    return;
  }

  submitButton.disabled = true;
  try {
    await fetchJson("/api/v1/products", globalThis.fetch, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(input)
    });
    form.reset();
    showMessage("Бараа амжилттай нэмэгдлээ.", "success");
    await loadProducts();
  } catch (error) {
    const api = error.details?.error;
    if (error instanceof HttpResponseError && error.status === 409) {
      fieldError("sku", api?.message || "Энэ SKU бүртгэлтэй байна.");
    } else if (error instanceof HttpResponseError && error.status === 422) {
      const field = api?.details?.[0]?.field?.split(".").at(-1);
      fieldError(fieldNames.includes(field) ? field : "sku", api?.message || "Оролтын мэдээлэл буруу байна.");
    } else {
      showMessage("Барааг хадгалж чадсангүй. Дахин оролдоно уу.", "error");
    }
  } finally {
    submitButton.disabled = false;
  }
});

render();
loadProducts();
loadWarehouses();
