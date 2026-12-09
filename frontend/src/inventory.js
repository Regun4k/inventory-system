export function searchProducts(products, query = "") {
  if (!Array.isArray(products)) {
    throw new TypeError("products must be an array.");
  }

  const normalized = String(query ?? "").trim().toLocaleLowerCase();
  if (!normalized) return [...products];

  return products.filter((product) =>
    [product.sku, product.name].some((value) =>
      String(value ?? "").toLocaleLowerCase().includes(normalized)
    )
  );
}

export function sortProducts(products) {
  if (!Array.isArray(products)) {
    throw new TypeError("products must be an array.");
  }
  return [...products].sort((a, b) =>
    String(a.name ?? "").localeCompare(String(b.name ?? ""), "mn")
  );
}

/**
 * Applies stock movements in order. Outbound movements that exceed the
 * available balance are rejected instead of producing negative stock.
 * Quantities are positive safe integers, matching the current requirements.
 */
export function calculateBalance(movements = [], initialBalance = 0) {
  if (!Array.isArray(movements)) {
    throw new TypeError("movements must be an array.");
  }
  if (!Number.isSafeInteger(initialBalance) || initialBalance < 0) {
    throw new RangeError("Initial balance must be a non-negative safe integer.");
  }

  return movements.reduce((balance, movement) => {
    if (!movement || typeof movement !== "object") {
      throw new TypeError("Each movement must be an object.");
    }
    if (movement.direction !== "in" && movement.direction !== "out") {
      throw new TypeError("Movement direction must be in or out.");
    }
    if (!Number.isSafeInteger(movement.quantity) || movement.quantity <= 0) {
      throw new RangeError("Movement quantity must be a positive integer.");
    }

    if (movement.direction === "in") {
      const nextBalance = balance + movement.quantity;
      if (!Number.isSafeInteger(nextBalance)) {
        throw new RangeError("Calculated balance exceeds the safe integer range.");
      }
      return nextBalance;
    }

    if (movement.quantity > balance) {
      throw new RangeError("Outbound movement exceeds the available stock.");
    }
    return balance - movement.quantity;
  }, initialBalance);
}

export function validateProduct(input, products = []) {
  const sku = String(input?.sku ?? "").trim();
  const name = String(input?.name ?? "").trim();
  const unit = String(input?.unit ?? "").trim();

  if (!sku || !name || !unit) {
    return "SKU, нэр, нэгж заавал бөглөнө.";
  }

  const normalizedSku = sku.toLocaleLowerCase();
  if (products.some((product) =>
    String(product.sku ?? "").trim().toLocaleLowerCase() === normalizedSku
  )) {
    return "Энэ SKU бүртгэлтэй байна.";
  }

  return null;
}
