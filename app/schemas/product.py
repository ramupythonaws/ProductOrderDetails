# app/schemas/product.py

from typing import Optional
from pydantic import BaseModel
from decimal import Decimal


class ProductBase(BaseModel):
    productcode: str
    productname: str
    productline: str
    productscale: str
    productvendor: str
    productdescription: str
    quantityinstock: int
    buyprice: Decimal
    msrp: Decimal


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    productname: Optional[str] = None
    productscale: Optional[str] = None
    productvendor: Optional[str] = None
    productdescription: Optional[str] = None
    quantityinstock: Optional[int] = None
    buyprice: Optional[Decimal] = None
    msrp: Optional[Decimal] = None


class ProductRead(ProductBase):
    class Config:
        orm_mode = True


# In product.py
from app.schemas.productline import ProductLineRead

class ProductReadWithLine(ProductBase):
    productline_ref: Optional[ProductLineRead] = None

    class Config:
        orm_mode = True
