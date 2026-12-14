export class HttpResponseError extends Error {
  constructor(status, statusText = "") {
    super(`HTTP ${status} ${statusText}`.trim());
    this.name = "HttpResponseError";
    this.status = status;
  }
}

export class NetworkError extends Error {
  constructor(cause) {
    super("Сүлжээний хүсэлт амжилтгүй боллоо.", { cause });
    this.name = "NetworkError";
  }
}

export class InvalidJsonError extends Error {
  constructor(message = "Response body нь зөв JSON биш байна.", cause) {
    super(message, { cause });
    this.name = "InvalidJsonError";
  }
}

/**
 * Fetch JSON while keeping HTTP status, network failure and JSON parse failure
 * as three separate error categories. fetch does not reject for HTTP 404.
 */
export async function fetchJson(url, fetchImpl = globalThis.fetch) {
  if (typeof fetchImpl !== "function") {
    throw new TypeError("fetch implementation is required.");
  }

  let response;
  try {
    response = await fetchImpl(url, {
      headers: { Accept: "application/json" }
    });
  } catch (error) {
    throw new NetworkError(error);
  }

  if (!response || typeof response.ok !== "boolean") {
    throw new TypeError("Fetch response is invalid.");
  }
  if (!response.ok) {
    throw new HttpResponseError(response.status, response.statusText);
  }

  try {
    return await response.json();
  } catch (error) {
    throw new InvalidJsonError(undefined, error);
  }
}
