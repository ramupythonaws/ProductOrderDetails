

# DB models


from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime



class ProductLines(SQLModel, table=True):
    __tablename__ = "productlines"

    productline: str = Field(primary_key=True, max_length=50)
    textdescription: Optional[str] = Field(default=None)
    htmldescription: Optional[str] = Field(default=None)
    image: Optional[str] = Field(default=None)

    products: List["Products"] = Relationship(back_populates="productline_ref")


class Products(SQLModel, table=True):
    __tablename__ = "products"

    productcode: str = Field(primary_key=True, max_length=15)
    productname: str = Field(max_length=70)
    
    productline: str = Field(foreign_key="productlines.productline")
    productline_ref: Optional[ProductLines] = Relationship(back_populates="products")

    productscale: str = Field(max_length=10)
    productvendor: str = Field(max_length=50)
    productdescription: str

    quantityinstock: int
    buyprice: float  
    msrp: float



class Users(SQLModel, table=True):
    __tablename__ = "users"

    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True, max_length=50)
    email: str = Field(unique=True, max_length=100)
    hashed_password: str
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
