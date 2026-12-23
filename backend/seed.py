"""Optional demo seed. Never clears existing data."""
from datetime import date
import json
from pathlib import Path

from sqlalchemy import select
from .database import engine, SessionLocal
from .models import Base, Document, Product, Warehouse
from .schemas import DocumentInput, ProductInput
from . import service


def seed():
    Base.metadata.create_all(engine)
    fixture = Path(__file__).resolve().parents[1] / "frontend/data/products.json"
    rows = json.loads(fixture.read_text(encoding="utf-8"))
    with SessionLocal.begin() as db:
        warehouses = {}
        for code in ("A", "B"):
            item = db.scalar(select(Warehouse).where(Warehouse.code == code))
            if item is None:
                item = Warehouse(code=code, name=f"Агуулах {code}")
                db.add(item)
                db.flush()
            warehouses[code] = item.id
        for row in rows:
            p = db.scalar(select(Product).where(Product.sku == row["sku"]))
            if p is None:
                service.add_product(db, ProductInput(sku=row["sku"], name=row["name"], unit=row["unit"]))
        ids = {p.sku: p.id for p in db.scalars(select(Product))}
        for code, lines in (
            ("A", [{"product_id": ids[row["sku"]], "quantity": row["quantity"]} for row in rows if row["quantity"] > 0]),
            ("B", [{"product_id": ids["P01"], "quantity": 2}]),
        ):
            number = f"DEMO-OPEN-{code}"
            if db.scalar(select(Document.id).where(Document.document_no == number)) is None:
                doc = service.add_document(db, DocumentInput(document_no=number, type="receipt",
                    warehouse_id=warehouses[code], document_date=date.today(), lines=lines))
                service.post_document(db, doc["id"])


if __name__ == "__main__":
    seed()
    print("Demo data ready.")
