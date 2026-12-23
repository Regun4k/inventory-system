"""Real Chromium against a running FastAPI server; fault routes are isolated UI tests.

Run: python tests/browser_e2e.py --output docs/screenshots
Uses an isolated temporary SQLite database unless BROWSER_DATABASE_URL points
to an explicitly dedicated *_test database (e.g. CI MySQL service).
"""
import argparse
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def wait_server(url, proc):
    for _ in range(100):
        if proc.poll() is not None:
            raise RuntimeError("Server stopped before starting.")
        try:
            with urllib.request.urlopen(url + "/api/v1/products", timeout=1) as response:
                if response.status == 200:
                    return
        except OSError:
            time.sleep(0.15)
    raise RuntimeError("Server did not start.")


def run(url, output, executable):
    results = []

    def passed(name):
        results.append(name)
        print("PASS:", name, flush=True)

    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=executable, headless=True, args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1150, "height": 870})
        js_errors = []
        console_errors = []
        page.on("pageerror", lambda error: js_errors.append(str(error)))
        page.on("console", lambda event: console_errors.append(event.text) if event.type == "error" else None)
        page.goto(url + "/frontend/")
        expect(page.locator("#load-state")).to_contain_text("амжилттай ачаалагдлаа")
        expect(page.locator("#products-body tr")).to_have_count(5)
        expect(page.locator("#warehouse-filter")).to_be_visible()
        expect(page.locator("#data-source")).to_contain_text("FastAPI")
        page.screenshot(path=output / "01-initial.png", full_page=True)
        passed("Live API initial render (five seeded products)")

        page.keyboard.press("Tab")
        expect(page.locator("#search")).to_be_focused()
        outline = page.locator("#search").evaluate("(e) => getComputedStyle(e).outlineStyle")
        assert outline != "none", outline
        for selector in ("#sku", "#name", "#unit", "#product-form button"):
            page.keyboard.press("Tab")
            expect(page.locator(selector)).to_be_focused()
        page.keyboard.press("Shift+Tab")
        expect(page.locator("#unit")).to_be_focused()
        page.keyboard.press("Tab")
        page.keyboard.press("Enter")
        expect(page.locator("#sku")).to_be_focused()
        expect(page.locator("#sku")).to_have_attribute("aria-invalid", "true")
        expect(page.locator("#message")).to_have_attribute("role", "alert")
        expect(page.locator("#message")).to_contain_text("заавал бөглөнө")
        page.screenshot(path=output / "02-validation.png", full_page=True)
        passed("Tab/Shift+Tab, visible focus, keyboard validation and alert")

        snap = page.locator("main").aria_snapshot()
        assert 'textbox "SKU"' in snap and 'textbox "Барааны нэр"' in snap and 'alert' in snap, snap
        passed("Chromium accessibility tree: labelled inputs and validation alert")

        page.locator("#sku").fill("p01")
        page.locator("#name").fill("Duplicate")
        page.locator("#unit").fill("pcs")
        page.locator("#product-form button").click()
        expect(page.locator("#message")).to_contain_text("бүртгэлтэй")
        expect(page.locator("#sku")).to_be_focused()
        passed("Case-insensitive duplicate SKU blocked in the UI")

        # Keyboard-only entry and activation after validation.
        page.locator("#sku").fill("G2-TEST")
        page.keyboard.press("Tab")
        expect(page.locator("#name")).to_be_focused()
        page.locator("#name").fill("G2 test product")
        page.keyboard.press("Tab")
        expect(page.locator("#unit")).to_be_focused()
        page.locator("#unit").fill("pcs")
        page.keyboard.press("Tab")
        page.keyboard.press("Enter")
        expect(page.locator("#message")).to_contain_text("амжилттай нэмэгдлээ")
        expect(page.locator("#products-body")).to_contain_text("G2-TEST")
        expect(page.locator("#message")).to_have_attribute("role", "status")
        page.screenshot(path=output / "03-success.png", full_page=True)
        passed("Real POST from browser, success notice and updated table")

        page.reload()
        expect(page.locator("#products-body")).to_contain_text("G2-TEST")
        api = page.request
        listed = api.get(url + "/api/v1/products?q=G2-TEST")
        assert listed.ok and listed.json()[0]["sku"] == "G2-TEST"
        duplicate = api.post(url + "/api/v1/products", data={"sku": "g2-test", "name": "duplicate", "unit": "pcs"})
        assert duplicate.status == 409 and duplicate.json()["error"]["code"] == "SKU_EXISTS"
        invalid = api.post(url + "/api/v1/products", data={"sku": "", "name": "invalid", "unit": "pcs"})
        assert invalid.status == 422
        passed("Live database persistence after reload; real API 409 and 422")

        page.locator("#warehouse").select_option(label="Агуулах B")
        expect(page.locator("#load-state")).to_contain_text("амжилттай ачаалагдлаа")
        row = page.locator("#products-body tr").filter(has_text="P01")
        expect(row.locator("td").last).to_have_text("2")
        expect(page.locator("#products-body tr").filter(has_text="G2-TEST").locator("td").last).to_have_text("0")
        page.screenshot(path=output / "04-warehouse-b.png", full_page=True)
        passed("Real API warehouse B filter: P01=2; new SKU=0")
        page.locator("#warehouse").select_option("")
        expect(page.locator("#products-body tr").filter(has_text="P01").locator("td").last).to_have_text("12")

        page.locator("#search").fill("no-match-987")
        expect(page.locator("#empty-state")).to_be_visible()
        expect(page.locator("#empty-state")).to_contain_text("олдсонгүй")
        page.locator("#search").fill("")
        expect(page.locator("#empty-state")).to_be_hidden()
        expect(page.locator("#products-body tr")).to_have_count(6)
        passed("Search empty state and recovery")

        page.locator("#sku").fill("G2-TEXT")
        page.locator("#name").fill('<img src=x onerror="alert(1)">')
        page.locator("#unit").fill("pcs")
        page.locator("#product-form button").click()
        expect(page.locator("#products-body")).to_contain_text('<img src=x onerror="alert(1)">')
        expect(page.locator("#products-body img")).to_have_count(0)
        passed("HTML-like input remains text, not an injected DOM element")
        assert not js_errors, js_errors
        # 409/422 from intentionally invalid API requests can create console
        # network-error messages; no unexpected JS page errors are allowed.

        # Fault scenarios exercise the actual page's fetch handling. These
        # deliberately mocked responses are NOT backend-integration evidence.
        page.goto(url + "/frontend/?source=fixture")
        expect(page.locator("#products-body tr")).to_have_count(5)
        expect(page.locator("#data-source")).to_contain_text("static JSON")
        passed("Original L14 static fixture mode stays runnable")
        pattern = "**/data/products.json"
        def delayed(route):
            time.sleep(0.6)
            route.fulfill(status=200, content_type="application/json", body="[]")

        page.route(pattern, delayed)
        page.reload(wait_until="domcontentloaded")
        expect(page.locator("#load-state")).to_contain_text("ачаалж байна")
        expect(page.locator("#load-state")).to_contain_text("жагсаалт хоосон")
        expect(page.locator("#empty-state")).to_be_visible()
        page.unroute(pattern, delayed)
        passed("L14 loading then successful empty response")

        scenarios = [
            ("HTTP 404", lambda route: route.fulfill(status=404, body="not found"), "HTTP алдаа: 404"),
            ("network failure", lambda route: route.abort("failed"), "Сүлжээний алдаа"),
            ("invalid JSON", lambda route: route.fulfill(status=200, content_type="application/json", body="{bad json"), "JSON алдаа"),
            ("invalid JSON shape", lambda route: route.fulfill(status=200, content_type="application/json", body='{"x": 1}'), "JSON алдаа"),
        ]
        for name, handler, expected in scenarios:
            page.route(pattern, handler)
            page.reload()
            expect(page.locator("#load-state")).to_contain_text(expected)
            expect(page.locator("#retry-load")).to_be_visible()
            expect(page.locator("#empty-state")).to_be_hidden()
            if name == "HTTP 404":
                page.screenshot(path=output / "05-http-error.png", full_page=True)
            page.unroute(pattern, handler)
            page.locator("#retry-load").click()
            expect(page.locator("#load-state")).to_contain_text("амжилттай ачаалагдлаа")
            expect(page.locator("#products-body tr")).to_have_count(5)
            expect(page.locator("#retry-load")).to_be_hidden()
            passed("L14 " + name + " and retry recovery")

        page.set_viewport_size({"width": 390, "height": 844})
        page.goto(url + "/frontend/")
        expect(page.locator("#load-state")).to_contain_text("амжилттай ачаалагдлаа")
        expect(page.locator("#product-form button")).to_be_visible()
        passed("Mobile-sized Chromium viewport renders live UI")
        assert not js_errors, js_errors
        passed("No uncaught browser JavaScript errors")
        version = browser.version
        browser.close()
    report = {"browser": f"Chromium {version}", "database": "MySQL" if os.getenv("BROWSER_DATABASE_URL") else "SQLite",
              "passed": results, "uncaught_js_errors": js_errors,
              "expected_fault_console_errors": console_errors, "screen_reader": "NOT TESTED (accessibility tree checked only)"}
    (output / "browser-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(results)} browser evidence checks passed.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "docs/screenshots")
    parser.add_argument("--chromium", default=os.getenv("CHROMIUM_PATH"))
    args = parser.parse_args()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="inventory-browser-") as tmp:
        env = os.environ.copy()
        env["DATABASE_URL"] = env.get("BROWSER_DATABASE_URL", f"sqlite:///{tmp}/browser.sqlite3")
        if env.get("BROWSER_DATABASE_URL"):
            from sqlalchemy.engine import make_url
            assert make_url(env["DATABASE_URL"]).database.endswith("_test"), "Use a dedicated *_test database."
        # Explicit fresh seed, no destruction of user data.
        subprocess.run([sys.executable, "-m", "backend.seed"], cwd=ROOT, env=env, check=True)
        port = free_port()
        url = f"http://127.0.0.1:{port}"
        with open(Path(tmp) / "server.log", "w+") as log:
            proc = subprocess.Popen([sys.executable, "-m", "uvicorn", "backend.main:app",
                                     "--host", "127.0.0.1", "--port", str(port)], cwd=ROOT,
                                    env=env, stdout=log, stderr=subprocess.STDOUT)
            try:
                wait_server(url, proc)
                run(url, output, args.chromium)
            except Exception:
                log.seek(0)
                print(log.read(), file=sys.stderr)
                raise
            finally:
                proc.terminate()
                proc.wait(timeout=10)


if __name__ == "__main__":
    main()
