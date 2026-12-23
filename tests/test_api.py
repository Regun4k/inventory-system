"""API integration tests against SQLite locally and an isolated MySQL CI DB."""
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import sessionmaker

from backend.database import get_db, make_engine
from backend.main import app
from backend.models import Base, Balance, Warehouse


@pytest.fixture
def api(tmp_path: Path):
    url = os.getenv("TEST_DATABASE_URL", f"sqlite:///{tmp_path / 'test.sqlite3'}")
    engine = make_engine(url)
    if engine.dialect.name == "mysql":
        assert engine.url.database.endswith("_test"), "Use a dedicated *_test database."
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    sessions = sessionmaker(bind=engine)
    with sessions.begin() as db:
        db.add_all([Warehouse(id=1, code="A", name="Агуулах A"), Warehouse(id=2, code="B", name="Агуулах B")])

    def test_db():
        with sessions() as db:
            yield db

    app.dependency_overrides[get_db] = test_db
    client = TestClient(app)  # no lifespan: tests use only the isolated engine above
    try:
        yield client, sessions
    finally:
        app.dependency_overrides.clear()
        client.close()
        Base.metadata.drop_all(engine)
        engine.dispose()


def add_product(c, sku="P01"):
    r = c.post("/api/v1/products", json={"sku": sku, "name": "Дэвтэр", "unit": "pcs"})
    assert r.status_code == 201, r.text
    return r.json()["id"]


def draft(c, no, lines, kind="receipt", wh=1):
    return c.post("/api/v1/documents", json={
        "document_no": no, "type": kind, "warehouse_id": wh, "document_date": "2026-12-23",
        "lines": [{"product_id": p, "quantity": q} for p, q in lines],
    })


def post(c, doc):
    return c.post(f"/api/v1/documents/{doc}/post")


def reverse(c, doc):
    return c.post(f"/api/v1/documents/{doc}/reverse")


def balance(c, product, wh):
    rows = c.get(f"/api/v1/balances?warehouse_id={wh}").json()
    return next(r["quantity"] for r in rows if r["product_id"] == product)


def test_product_persists_and_validates(api):
    c, _ = api
    p = add_product(c)
    assert c.get("/api/v1/products?q=p01").json()[0]["id"] == p
    assert c.get("/api/v1/products?q=Дэвтэр").json()[0]["id"] == p
    assert c.get("/api/v1/products?q=no-such-sku").json() == []
    r = c.post("/api/v1/products", json={"sku": "p01", "name": "Duplicate", "unit": "pcs"})
    assert r.status_code == 409 and r.json()["error"]["code"] == "SKU_EXISTS"
    r = c.post("/api/v1/products", json={"sku": "", "name": "X", "unit": "pcs"})
    assert r.status_code == 422 and r.json()["error"]["details"]
    assert len(c.get("/api/v1/products").json()) == 1
    assert c.get("/api/v1/balances?warehouse_id=99").status_code == 404
    assert c.get("/api/v1/products?warehouse_id=0").status_code == 422


def test_two_warehouses_and_zero_low_stock(api):
    c, _ = api
    p = add_product(c)
    assert balance(c, p, 1) == balance(c, p, 2) == 0
    a = draft(c, "A1", [(p, 10)], wh=1)
    b = draft(c, "B1", [(p, 2)], wh=2)
    assert a.status_code == b.status_code == 201
    assert a.json()["status"] == "draft" and balance(c, p, 1) == 0
    assert post(c, a.json()["id"]).status_code == post(c, b.json()["id"]).status_code == 200
    assert balance(c, p, 1) == 10 and balance(c, p, 2) == 2
    assert c.get("/api/v1/products").json()[0]["quantity"] == 12
    assert c.get("/api/v1/products?warehouse_id=2").json()[0]["quantity"] == 2
    issue = draft(c, "B2", [(p, 3)], "issue", 2).json()["id"]
    r = post(c, issue)
    assert r.status_code == 409 and r.json()["error"]["code"] == "INSUFFICIENT_STOCK"
    assert balance(c, p, 1) == 10 and balance(c, p, 2) == 2
    by_wh = {row["warehouse_id"]: row for row in c.get("/api/v1/balances").json()}
    assert not by_wh[1]["low_stock"] and by_wh[2]["low_stock"]
    r = draft(c, "B3", [(p, 3)], wh=2)
    assert post(c, r.json()["id"]).status_code == 200
    assert c.get("/api/v1/balances?warehouse_id=2").json()[0]["low_stock"] is False


def test_multi_line_rollback_and_single_post(api):
    c, _ = api
    p, q = add_product(c), add_product(c, "P02")
    receipt = draft(c, "IN1", [(p, 10), (q, 2)]).json()["id"]
    assert post(c, receipt).status_code == 200
    assert post(c, receipt).status_code == 409
    assert len(c.get("/api/v1/movements").json()) == 2
    bad = draft(c, "OUT1", [(p, 5), (q, 3)], "issue").json()["id"]
    assert post(c, bad).status_code == 409
    assert c.get(f"/api/v1/documents/{bad}").json()["status"] == "draft"
    assert balance(c, p, 1) == 10 and balance(c, q, 1) == 2
    assert len(c.get("/api/v1/movements").json()) == 2
    good = draft(c, "OUT2", [(p, 10), (q, 1)], "issue").json()["id"]
    assert post(c, good).status_code == 200
    assert balance(c, p, 1) == 0 and balance(c, q, 1) == 1
    rev = reverse(c, good)
    assert rev.status_code == 201 and rev.json()["reversal_of_document_id"] == good
    assert c.get(f"/api/v1/documents/{good}").json()["status"] == "reversed"
    assert balance(c, p, 1) == 10 and balance(c, q, 1) == 2
    assert reverse(c, good).status_code == 409
    assert reverse(c, rev.json()["id"]).status_code == 409
    assert len(c.get("/api/v1/movements").json()) == 6


@pytest.mark.parametrize("quantity", [0, -1, 2.5, "2", True])
def test_reject_invalid_quantity(api, quantity):
    c, _ = api
    p = add_product(c)
    r = draft(c, "BAD", [(p, quantity)])
    assert r.status_code == 422
    assert r.json()["error"]["code"] == "VALIDATION_ERROR"
    assert balance(c, p, 1) == 0 and c.get("/api/v1/movements").json() == []


def test_cancel_duplicate_and_unknown(api):
    c, _ = api
    p = add_product(c)
    assert draft(c, "DUPLINE", [(p, 1), (p, 2)]).status_code == 422
    assert draft(c, "UNKNOWN", [(9999, 1)]).status_code == 422
    assert draft(c, "REV-123", [(p, 1)]).status_code == 422
    r = draft(c, "CANCEL", [(p, 1)])
    doc = r.json()["id"]
    assert draft(c, "CANCEL", [(p, 1)]).status_code == 409
    assert c.post(f"/api/v1/documents/{doc}/cancel").json()["status"] == "cancelled"
    assert post(c, doc).status_code == 409 and reverse(c, doc).status_code == 409
    assert balance(c, p, 1) == 0
    assert c.get("/api/v1/movements?product_id=9999").status_code == 404
    assert post(c, 9999).status_code == 404


def test_receipt_reversal_rejected_if_stock_consumed(api):
    c, _ = api
    p = add_product(c)
    receipt = draft(c, "IN1", [(p, 10)]).json()["id"]
    assert post(c, receipt).status_code == 200
    issue = draft(c, "OUT1", [(p, 9)], "issue").json()["id"]
    assert post(c, issue).status_code == 200
    assert reverse(c, receipt).status_code == 409
    assert c.get(f"/api/v1/documents/{receipt}").json()["status"] == "posted"
    assert balance(c, p, 1) == 1
    assert len(c.get("/api/v1/movements").json()) == 2


def test_constraints_and_concurrent_post(api):
    c, sessions = api
    p = add_product(c)
    d = draft(c, "IN1", [(p, 4)]).json()["id"]
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(lambda _: post(c, d).status_code, range(2)))
    assert sorted(results) == [200, 409]
    assert balance(c, p, 1) == 4
    assert len(c.get("/api/v1/movements").json()) == 1
    with pytest.raises(IntegrityError):
        with sessions.begin() as db:
            db.add(Balance(warehouse_id=1, product_id=p, quantity=12))
    with pytest.raises(IntegrityError):
        with sessions.begin() as db:
            db.add(Balance(warehouse_id=9999, product_id=p, quantity=1))
    with ThreadPoolExecutor(max_workers=2) as pool:
        out_ids = [draft(c, f"OUT{i}", [(p, 3)], "issue").json()["id"] for i in range(2)]
        results = list(pool.map(lambda doc: post(c, doc).status_code, out_ids))
    assert sorted(results) == [200, 409]
    assert balance(c, p, 1) == 1
