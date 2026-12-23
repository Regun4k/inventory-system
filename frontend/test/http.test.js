import test from "node:test";
import assert from "node:assert/strict";
import {
  fetchJson,
  HttpResponseError,
  InvalidJsonError,
  NetworkError
} from "../src/http.js";

const okResponse = (body) => ({
  ok: true,
  status: 200,
  statusText: "OK",
  json: async () => body
});

test("fetchJson returns parsed JSON for a successful response", async () => {
  const result = await fetchJson("/products", async () => okResponse([{ sku: "P01" }]));
  assert.deepEqual(result, [{ sku: "P01" }]);
});

test("fetchJson preserves an empty array as a successful empty result", async () => {
  const result = await fetchJson("/products", async () => okResponse([]));
  assert.deepEqual(result, []);
});

test("fetchJson rejects HTTP 404 without treating it as a network error", async () => {
  await assert.rejects(
    fetchJson("/missing", async () => ({
      ok: false, status: 404, statusText: "Not Found",
      json: async () => ({})
    })),
    (error) => error instanceof HttpResponseError && error.status === 404
  );
});

test("fetchJson identifies network failures separately", async () => {
  await assert.rejects(
    fetchJson("/products", async () => { throw new TypeError("offline"); }),
    NetworkError
  );
});

test("fetchJson identifies invalid JSON separately from HTTP errors", async () => {
  await assert.rejects(
    fetchJson("/products", async () => ({
      ok: true, status: 200, statusText: "OK",
      json: async () => { throw new SyntaxError("Unexpected token"); }
    })),
    InvalidJsonError
  );
});
