"""Business rules; each mutation runs in the router's single transaction."""
from datetime import date
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from .models import Balance, Document, DocumentLine, Movement, Product, Warehouse
from .schemas import DocumentInput, ProductInput

MAX_QUANTITY = 2147483647


class BusinessError(Exception):
    def __init__(self, status: int, code: str, message: str, details=None):
        self.status, self.code, self.message = status, code, message
        self.details = details or {}


def warehouse(db: Session, warehouse_id: int, lock=False):
    stmt = select(Warehouse).where(Warehouse.id == warehouse_id)
    result = db.scalar(stmt.with_for_update() if lock else stmt)
    if result is None:
        raise BusinessError(404, "WAREHOUSE_NOT_FOUND", "Агуулах олдсонгүй.")
    return result


def product_dict(product, quantity=0):
    return dict(id=product.id, sku=product.sku, name=product.name, unit=product.unit, quantity=quantity)


def list_products(db: Session, q="", warehouse_id=None):
    if warehouse_id is not None:
        warehouse(db, warehouse_id)
    stmt = select(Balance.product_id, func.sum(Balance.quantity)).group_by(Balance.product_id)
    if warehouse_id is not None:
        stmt = stmt.where(Balance.warehouse_id == warehouse_id)
    totals = dict(db.execute(stmt).all())
    query = q.strip().casefold()
    return [
        product_dict(p, totals.get(p.id, 0)) for p in db.scalars(select(Product).order_by(Product.id))
        if not query or query in p.sku.casefold() or query in p.name.casefold()
    ]


def add_product(db: Session, data: ProductInput):
    sku = data.sku.upper()
    if len(sku) > 64:
        raise BusinessError(422, "VALIDATION_ERROR", "SKU хэт урт байна.")
    if db.scalar(select(Product.id).where(Product.sku == sku)) is not None:
        raise BusinessError(409, "SKU_EXISTS", "Энэ SKU бүртгэлтэй байна.")
    p = Product(sku=sku, name=data.name, unit=data.unit)
    db.add(p)
    db.flush()
    return product_dict(p)


def list_warehouses(db: Session):
    return [dict(id=w.id, code=w.code, name=w.name) for w in db.scalars(select(Warehouse).order_by(Warehouse.id))]


def list_balances(db: Session, warehouse_id=None):
    if warehouse_id is not None:
        warehouse(db, warehouse_id)
    warehouses = list_warehouses(db)
    products = list_products(db)
    balances = {(b.warehouse_id, b.product_id): b.quantity for b in db.scalars(select(Balance))}
    return [
        dict(warehouse_id=w["id"], warehouse_code=w["code"], warehouse_name=w["name"],
             product_id=p["id"], sku=p["sku"], name=p["name"], unit=p["unit"],
             quantity=balances.get((w["id"], p["id"]), 0),
             low_stock=balances.get((w["id"], p["id"]), 0) < 5)
        for w in warehouses if warehouse_id is None or w["id"] == warehouse_id
        for p in products
    ]


def doc_dict(doc):
    return dict(id=doc.id, document_no=doc.document_no, type=doc.type, status=doc.status,
                warehouse_id=doc.warehouse_id, document_date=doc.document_date.isoformat(),
                reversal_of_document_id=doc.reversal_of_document_id,
                lines=[dict(id=line.id, product_id=line.product_id, warehouse_id=line.warehouse_id,
                            quantity=line.quantity) for line in doc.lines])


def get_document(db: Session, doc_id: int, lock=False):
    stmt = select(Document).where(Document.id == doc_id)
    doc = db.scalar(stmt.with_for_update() if lock else stmt)
    if doc is None:
        raise BusinessError(404, "DOCUMENT_NOT_FOUND", "Баримт олдсонгүй.")
    return doc


def add_document(db: Session, data: DocumentInput):
    warehouse(db, data.warehouse_id)
    if data.document_no.upper().startswith('REV-'):
        raise BusinessError(422, 'RESERVED_DOCUMENT_NO', 'REV- дугаар нь буцаалтын баримтад зориулагдсан.')
    ids = [line.product_id for line in data.lines]
    if len(set(ids)) != len(ids):
        raise BusinessError(422, "DUPLICATE_LINE", "Нэг барааг давхар мөрөөр оруулахгүй.")
    found = set(db.scalars(select(Product.id).where(Product.id.in_(ids))))
    if found != set(ids):
        raise BusinessError(422, "UNKNOWN_PRODUCT", "Бүртгэлгүй барааны ID байна.")
    if db.scalar(select(Document.id).where(Document.document_no == data.document_no)) is not None:
        raise BusinessError(409, "DOCUMENT_NO_EXISTS", "Баримтын дугаар давхардсан.")
    doc = Document(document_no=data.document_no, type=data.type, status="draft",
                   warehouse_id=data.warehouse_id, document_date=data.document_date)
    doc.lines = [DocumentLine(product_id=line.product_id, warehouse_id=data.warehouse_id,
                              quantity=line.quantity) for line in data.lines]
    db.add(doc)
    db.flush()
    return doc_dict(doc)


def apply_movements(db: Session, doc):
    # Lock the warehouse even when a balance row does not exist yet. All stock
    # writers follow the same order: document, then warehouse, then balances.
    warehouse(db, doc.warehouse_id, lock=True)
    changes = []
    direction = "in" if doc.type == "receipt" else "out"
    for line in sorted(doc.lines, key=lambda row: row.product_id):
        balance = db.scalar(select(Balance).where(
            Balance.warehouse_id == line.warehouse_id,
            Balance.product_id == line.product_id,
        ).with_for_update())
        current = balance.quantity if balance else 0
        new = current + line.quantity * (1 if direction == "in" else -1)
        if new < 0:
            raise BusinessError(409, "INSUFFICIENT_STOCK", "Үлдэгдэл хүрэлцэхгүй.",
                                dict(product_id=line.product_id, available=current, requested=line.quantity))
        if new > MAX_QUANTITY:
            raise BusinessError(409, "BALANCE_LIMIT", "Үлдэгдлийн дээд хязгаарыг давлаа.")
        changes.append((line, balance, new))
    # Validate every line before making any write. The transaction commits all
    # balance updates, journal rows and status together or rolls back all.
    for line, balance, new in changes:
        if balance is None:
            db.add(Balance(warehouse_id=line.warehouse_id, product_id=line.product_id, quantity=new))
        else:
            balance.quantity = new
        db.add(Movement(document_line_id=line.id, warehouse_id=line.warehouse_id,
                        product_id=line.product_id, direction=direction, quantity=line.quantity))
    doc.status = "posted"
    db.flush()


def post_document(db: Session, doc_id: int):
    doc = get_document(db, doc_id, lock=True)
    if doc.status != "draft":
        raise BusinessError(409, "INVALID_STATE", "Зөвхөн DRAFT баримтыг батална.")
    apply_movements(db, doc)
    return doc_dict(doc)


def reverse_document(db: Session, doc_id: int):
    original = get_document(db, doc_id, lock=True)
    if original.status != "posted" or original.reversal_of_document_id is not None:
        raise BusinessError(409, "INVALID_STATE", "Зөвхөн эх POSTED баримтыг нэг удаа буцаана.")
    reversal = Document(document_no=f"REV-{original.id}", type="issue" if original.type == "receipt" else "receipt",
                        status="draft", warehouse_id=original.warehouse_id,
                        document_date=date.today(), reversal_of_document_id=original.id)
    reversal.lines = [DocumentLine(warehouse_id=line.warehouse_id, product_id=line.product_id,
                                   quantity=line.quantity) for line in original.lines]
    db.add(reversal)
    db.flush()
    apply_movements(db, reversal)
    original.status = "reversed"
    db.flush()
    return doc_dict(reversal)


def cancel_document(db: Session, doc_id: int):
    doc = get_document(db, doc_id, lock=True)
    if doc.status != "draft":
        raise BusinessError(409, "INVALID_STATE", "Зөвхөн DRAFT баримтыг цуцална.")
    doc.status = "cancelled"
    db.flush()
    return doc_dict(doc)


def list_movements(db: Session, product_id=None, warehouse_id=None):
    if warehouse_id is not None:
        warehouse(db, warehouse_id)
    if product_id is not None and db.get(Product, product_id) is None:
        raise BusinessError(404, "PRODUCT_NOT_FOUND", "Бараа олдсонгүй.")
    stmt = select(Movement, Document).join(DocumentLine, Movement.document_line_id == DocumentLine.id).join(
        Document, DocumentLine.document_id == Document.id)
    if warehouse_id is not None:
        stmt = stmt.where(Movement.warehouse_id == warehouse_id)
    if product_id is not None:
        stmt = stmt.where(Movement.product_id == product_id)
    return [dict(id=m.id, product_id=m.product_id, warehouse_id=m.warehouse_id,
                 direction=m.direction, quantity=m.quantity, document_id=d.id, document_no=d.document_no,
                 document_date=d.document_date.isoformat(), reversal_of_document_id=d.reversal_of_document_id)
            for m, d in db.execute(stmt.order_by(Movement.id))]
