export function searchProducts(products, query = "") {
  const normalized = String(query).trim().toLocaleLowerCase();
  if (!normalized) return [...products];
  return products.filter((product) =>
    [product.sku, product.name].some((value) =>
      String(value).toLocaleLowerCase().includes(normalized)
    )
  );
}

export function sortProducts(products) {
  return [...products].sort((a, b) => a.name.localeCompare(b.name, "mn"));
}

export function calculateBalance(movements = []) {
  return movements.reduce((balance, movement) => {
    const quantity = Number(movement.quantity);
    if (!Number.isFinite(quantity) || quantity <= 0) return balance;
    if (movement.direction === "in") return balance + quantity;
    if (movement.direction === "out") return balance - quantity;
    return balance;
  }, 0);
}

export function validateProduct(input, products) {
  const sku = String(input.sku ?? "").trim();
  const name = String(input.name ?? "").trim();
  const unit = String(input.unit ?? "").trim();
  if (!sku || !name || !unit) return "SKU, нэр, нэгж заавал бөглөнө.";
  if (products.some((product) => product.sku.toLowerCase() === sku.toLowerCase()))
    return "Энэ SKU бүртгэлтэй байна.";
  return null;
}
