# app/api/v1/endpoints/productlines.py

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from typing import List

from app.schemas.productline import (
    ProductLineCreate,
    ProductLineRead,
    ProductLineUpdate,
)
from app.db.models import ProductLines
from app.crud import productline_crud
from app.db.database import get_session
from app.auth.auth_handler import get_current_user
from app.db.models import Users

router = APIRouter(prefix="/productlines", tags=["ProductLines"])

# session = next(get_session())


@router.post("/", response_model=ProductLineRead)
def create_product_line(data: ProductLineCreate, db: Session = Depends(get_session)):
    obj = ProductLines(**data.dict())
    return productline_crud.create_product_line(db, obj)


@router.get("/", response_model=List[ProductLineRead])
def list_product_lines(db: Session = Depends(get_session), current_user: Users = Depends(get_current_user)):
    return productline_crud.get_all_product_lines(db)


@router.get("/{productline}", response_model=ProductLineRead)
def get_product_line(productline: str, db: Session = Depends(get_session)):
    obj = productline_crud.get_product_line(db, productline)
    if not obj:
        raise HTTPException(status_code=404, detail="Product line not found")
    return obj


@router.put("/{productline}", response_model=ProductLineRead)
def update_product_line(productline: str, updates: ProductLineUpdate, db: Session = Depends(get_session)):
    obj = productline_crud.update_product_line(db, productline, updates.dict(exclude_unset=True))
    if not obj:
        raise HTTPException(status_code=404, detail="Product line not found")
    return obj


@router.delete("/{productline}", status_code=204)
def delete_product_line(productline: str, db: Session = Depends(get_session)):
    success = productline_crud.delete_product_line(db, productline)
    if not success:
        raise HTTPException(status_code=404, detail="Product line not found")
