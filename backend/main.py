"""FastAPI router and same-origin frontend, implementing the L11 API contract."""
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from .database import engine, get_db
from .models import Base
from .schemas import DocumentInput, ProductInput
from . import service

ROOT = Path(__file__).resolve().parents[1]
DB = Annotated[Session, Depends(get_db)]
Id = Annotated[int | None, Query(gt=0)]


@asynccontextmanager
async def lifespan(_app):
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="Inventory System", version="1.0", lifespan=lifespan)
api = APIRouter(prefix="/api/v1")


def error_response(status, code, message, details=None):
    return JSONResponse(status_code=status, content={"error": {
        "code": code, "message": message, "details": details or {}
    }})


@app.exception_handler(service.BusinessError)
async def business_error(_request: Request, error: service.BusinessError):
    return error_response(error.status, error.code, error.message, error.details)


@app.exception_handler(RequestValidationError)
async def validation_error(_request: Request, error: RequestValidationError):
    details = [{"field": ".".join(map(str, item["loc"])), "message": item["msg"]} for item in error.errors()]
    return error_response(422, "VALIDATION_ERROR", "Оролтын мэдээлэл буруу байна.", details)


def write(db, action, *args, conflict="CONFLICT"):
    try:
        with db.begin():
            result = action(db, *args)
        return result
    except IntegrityError:
        # A concurrent insert may win between the existence check and insert.
        # The transaction context rolls back, including any stock writes.
        raise service.BusinessError(409, conflict, "Өгөгдлийн давхардал эсвэл зөрчил гарлаа.") from None


@api.get("/products")
def products(db: DB, q: Annotated[str, Query(max_length=200)] = "", warehouse_id: Id = None):
    return service.list_products(db, q, warehouse_id)


@api.post("/products", status_code=201)
def create_product(data: ProductInput, db: DB):
    return write(db, service.add_product, data, conflict="SKU_EXISTS")


@api.get("/warehouses")
def warehouses(db: DB):
    return service.list_warehouses(db)


@api.get("/balances")
def balances(db: DB, warehouse_id: Id = None):
    return service.list_balances(db, warehouse_id)


@api.post("/documents", status_code=201)
def create_document(data: DocumentInput, db: DB):
    return write(db, service.add_document, data, conflict="DOCUMENT_NO_EXISTS")


@api.get("/documents/{doc_id}")
def document(doc_id: int, db: DB):
    return service.doc_dict(service.get_document(db, doc_id))


@api.post("/documents/{doc_id}/post")
def post_document(doc_id: int, db: DB):
    return write(db, service.post_document, doc_id)


@api.post("/documents/{doc_id}/reverse", status_code=201)
def reverse_document(doc_id: int, db: DB):
    return write(db, service.reverse_document, doc_id)


@api.post("/documents/{doc_id}/cancel")
def cancel_document(doc_id: int, db: DB):
    return write(db, service.cancel_document, doc_id)


@api.get("/movements")
def movements(db: DB, product_id: Id = None, warehouse_id: Id = None):
    return service.list_movements(db, product_id, warehouse_id)


app.include_router(api)


@app.get("/", include_in_schema=False)
def index():
    return RedirectResponse("/frontend/")


app.mount("/frontend", StaticFiles(directory=ROOT / "frontend", html=True), name="frontend")
