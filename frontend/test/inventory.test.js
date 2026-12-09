import test from "node:test";
import assert from "node:assert/strict";
import {
  calculateBalance,
  searchProducts,
  sortProducts,
  validateProduct
} from "../src/inventory.js";

const sample = [
  { sku: "P01", name: "Дэвтэр", quantity: 10 },
  { sku: "P02", name: "Бал", quantity: 4 }
];

test("search filters SKU and name without mutating the source", () => {
  const before = structuredClone(sample);
  assert.equal(searchProducts(sample, "p01").length, 1);
  assert.equal(searchProducts(sample, "дЭвТэР").length, 1);
  assert.deepEqual(sample, before);
});

test("empty or whitespace search returns a copy of every product", () => {
  const result = searchProducts(sample, "   ");
  assert.deepEqual(result, sample);
  assert.notEqual(result, sample);
});

test("search with no match returns an empty array", () => {
  assert.deepEqual(searchProducts(sample, "not-found"), []);
});

test("sort returns a sorted copy and leaves the source unchanged", () => {
  const result = sortProducts(sample);
  assert.equal(result[0].name, "Бал");
  assert.equal(sample[0].name, "Дэвтэр");
  assert.notEqual(result, sample);
});

test("movement balance calculates 10 + 5 - 4 = 11", () => {
  assert.equal(calculateBalance([
    { direction: "in", quantity: 10 },
    { direction: "in", quantity: 5 },
    { direction: "out", quantity: 4 }
  ]), 11);
});

test("outbound movement equal to available stock results in zero", () => {
  assert.equal(calculateBalance([
    { direction: "out", quantity: 10 }
  ], 10), 0);
});

test("empty movement list preserves the supplied opening balance", () => {
  assert.equal(calculateBalance([], 7), 7);
});

test("outbound movement greater than available stock is rejected", () => {
  assert.throws(
    () => calculateBalance([{ direction: "out", quantity: 6 }], 5),
    { name: "RangeError", message: /exceeds the available stock/ }
  );
});

test("invalid movement quantities and directions are rejected", () => {
  for (const quantity of [0, -1, 2.5, "4", NaN, Infinity]) {
    assert.throws(
      () => calculateBalance([{ direction: "in", quantity }]),
      RangeError
    );
  }
  assert.throws(
    () => calculateBalance([{ direction: "transfer", quantity: 1 }]),
    TypeError
  );
});

test("validation rejects empty fields and duplicate SKU without case sensitivity", () => {
  assert.ok(validateProduct({ sku: "", name: "X", unit: "pc" }, []));
  assert.ok(validateProduct({ sku: " P01 ", name: "X", unit: "pc" }, sample));
  assert.ok(validateProduct({ sku: "P03", name: "  ", unit: "pc" }, sample));
});

test("validation accepts a new unique product", () => {
  assert.equal(
    validateProduct({ sku: "P03", name: "Цаас", unit: "боодол" }, sample),
    null
  );
});
