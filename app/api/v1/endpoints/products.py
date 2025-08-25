# app/api/v1/endpoints/products.py

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from typing import List

from app.schemas.product import (
    ProductCreate,
    ProductRead,
    ProductUpdate
)
from app.db.models import Products
from app.crud import product_crud
from app.db.database import get_session

router = APIRouter(prefix="/products", tags=["Products"])
# session = next(get_session())

@router.post("/", response_model=ProductRead)
def create_product(data: ProductCreate, db: Session = Depends(get_session)):
    obj = Products(**data.dict())
    return product_crud.create_product(db, obj)


# @router.get("/hello")
# def mycode():
#     return "Hello World"

@router.get("/", response_model=List[ProductRead])
def list_products(db: Session = Depends(get_session)):
    return product_crud.get_all_products(db)


@router.get("/{productcode}", response_model=ProductRead)
def get_product(productcode: str, db: Session = Depends(get_session)):
    obj = product_crud.get_product(db, productcode)
    if not obj:
        raise HTTPException(status_code=404, detail="Product not found")
    return obj


@router.put("/{productcode}", response_model=ProductRead)
def update_product(productcode: str, updates: ProductUpdate, db: Session = Depends(get_session)):
    obj = product_crud.update_product(db, productcode, updates.dict(exclude_unset=True))
    if not obj:
        raise HTTPException(status_code=404, detail="Product not found")
    return obj


@router.delete("/{productcode}", status_code=204)
def delete_product(productcode: str, db: Session = Depends(get_session)):
    success = product_crud.delete_product(db, productcode)
    if not success:
        raise HTTPException(status_code=404, detail="Product not found")
