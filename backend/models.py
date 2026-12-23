"""Relational model from L09/L10: balances, document rows and stock journal."""
from datetime import date
from sqlalchemy import CheckConstraint, Date, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "products"
    id: Mapped[int] = mapped_column(primary_key=True)
    sku: Mapped[str] = mapped_column(String(64), unique=True)
    name: Mapped[str] = mapped_column(String(200))
    unit: Mapped[str] = mapped_column(String(40))


class Warehouse(Base):
    __tablename__ = "warehouses"
    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(64), unique=True)
    name: Mapped[str] = mapped_column(String(200))


class Balance(Base):
    __tablename__ = "balances"
    __table_args__ = (CheckConstraint("quantity >= 0", name="ck_balance_nonnegative"),)
    warehouse_id: Mapped[int] = mapped_column(ForeignKey("warehouses.id"), primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), primary_key=True)
    quantity: Mapped[int] = mapped_column(Integer, default=0)


class Document(Base):
    __tablename__ = "documents"
    __table_args__ = (
        CheckConstraint("status IN ('draft','posted','reversed','cancelled')", name="ck_doc_status"),
        CheckConstraint("type IN ('receipt','issue')", name="ck_doc_type"),
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    document_no: Mapped[str] = mapped_column(String(64), unique=True)
    type: Mapped[str] = mapped_column(String(12))
    status: Mapped[str] = mapped_column(String(12), default="draft")
    warehouse_id: Mapped[int] = mapped_column(ForeignKey("warehouses.id"))
    document_date: Mapped[date] = mapped_column(Date)
    reversal_of_document_id: Mapped[int | None] = mapped_column(ForeignKey("documents.id"), unique=True)
    lines: Mapped[list["DocumentLine"]] = relationship(back_populates="document", order_by="DocumentLine.id")


class DocumentLine(Base):
    __tablename__ = "document_lines"
    __table_args__ = (
        UniqueConstraint("document_id", "product_id", "warehouse_id", name="uq_document_product_warehouse"),
        CheckConstraint("quantity > 0", name="ck_line_positive"),
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    document_id: Mapped[int] = mapped_column(ForeignKey("documents.id"))
    warehouse_id: Mapped[int] = mapped_column(ForeignKey("warehouses.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    quantity: Mapped[int] = mapped_column(Integer)
    document: Mapped[Document] = relationship(back_populates="lines")


class Movement(Base):
    __tablename__ = "stock_movements"
    __table_args__ = (
        CheckConstraint("quantity > 0", name="ck_movement_positive"),
        CheckConstraint("direction IN ('in','out')", name="ck_movement_direction"),
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    document_line_id: Mapped[int] = mapped_column(ForeignKey("document_lines.id"), unique=True)
    warehouse_id: Mapped[int] = mapped_column(ForeignKey("warehouses.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    direction: Mapped[str] = mapped_column(String(3))
    quantity: Mapped[int] = mapped_column(Integer)
