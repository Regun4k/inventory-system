import test from "node:test";
import assert from "node:assert/strict";
import { calculateBalance, searchProducts, sortProducts, validateProduct } from "../src/inventory.js";

const sample = [
  { sku: "P01", name: "Дэвтэр", quantity: 10 },
  { sku: "P02", name: "Бал", quantity: 4 }
];

test("search filters SKU/name without mutating source", () => {
  const before = structuredClone(sample);
  assert.equal(searchProducts(sample, "p01").length, 1);
  assert.deepEqual(sample, before);
});

test("sort returns sorted copy", () => {
  const result = sortProducts(sample);
  assert.equal(result[0].name, "Бал");
  assert.equal(sample[0].name, "Дэвтэр");
});

test("movement balance is 10 + 5 - 4 = 11", () => {
  assert.equal(calculateBalance([
    { direction: "in", quantity: 10 },
    { direction: "in", quantity: 5 },
    { direction: "out", quantity: 4 }
  ]), 11);
});

test("empty, zero and invalid quantities", () => {
  assert.equal(calculateBalance([]), 0);
  assert.equal(calculateBalance([{ direction: "in", quantity: 0 }]), 0);
  assert.equal(calculateBalance([{ direction: "in", quantity: "bad" }]), 0);
});

test("validates required fields and duplicate SKU", () => {
  assert.ok(validateProduct({ sku: "", name: "X", unit: "pc" }, []));
  assert.ok(validateProduct({ sku: "p01", name: "X", unit: "pc" }, sample));
  assert.equal(validateProduct({ sku: "P03", name: "Y", unit: "pc" }, sample), null);
});
