from datetime import date
from typing import Annotated, Literal
from pydantic import BaseModel, ConfigDict, Field, StringConstraints

Text64 = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=64)]
Text200 = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)]
Text40 = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=40)]
PositiveInt = Annotated[int, Field(strict=True, gt=0, le=2147483647)]


class ProductInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    sku: Text64
    name: Text200
    unit: Text40


class LineInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    product_id: PositiveInt
    quantity: PositiveInt


class DocumentInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    document_no: Text64
    type: Literal["receipt", "issue"]
    warehouse_id: PositiveInt
    document_date: date
    lines: Annotated[list[LineInput], Field(min_length=1, max_length=500)]
