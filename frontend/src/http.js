export class HttpResponseError extends Error {
  constructor(status, statusText = "", details = null) {
    super(`HTTP ${status} ${statusText}`.trim());
    this.name = "HttpResponseError";
    this.status = status;
    this.details = details;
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
export async function fetchJson(url, fetchImpl = globalThis.fetch, options = {}) {
  if (typeof fetchImpl !== "function") {
    throw new TypeError("fetch implementation is required.");
  }

  let response;
  try {
    response = await fetchImpl(url, {
      ...options,
      headers: { Accept: "application/json", ...options.headers }
    });
  } catch (error) {
    throw new NetworkError(error);
  }

  if (!response || typeof response.ok !== "boolean") {
    throw new TypeError("Fetch response is invalid.");
  }
  if (!response.ok) {
    let details = null;
    try { details = await response.json(); } catch { /* HTTP status is still valid. */ }
    throw new HttpResponseError(response.status, response.statusText, details);
  }

  try {
    return await response.json();
  } catch (error) {
    throw new InvalidJsonError(undefined, error);
  }
}
