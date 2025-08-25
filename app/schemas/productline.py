# app/schemas/productline.py

from typing import Optional, List
from pydantic import BaseModel


class ProductLineBase(BaseModel):
    productline: str
    textdescription: Optional[str] = None
    htmldescription: Optional[str] = None
    image: Optional[str] = None


class ProductLineCreate(ProductLineBase):
    pass


class ProductLineUpdate(BaseModel):
    textdescription: Optional[str] = None
    htmldescription: Optional[str] = None
    image: Optional[str] = None


# Used for response (can include products optionally)
class ProductLineRead(ProductLineBase):
    class Config:
        orm_mode = True
