# app/crud/product_crud.py

from sqlmodel import Session, select
from app.db.models import Products
from typing import Optional, List


def create_product(db: Session, product: Products) -> Products:
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def get_product(db: Session, productcode: str) -> Optional[Products]:
    return db.get(Products, productcode)


def get_all_products(db: Session, skip: int = 0, limit: int = 100) -> List[Products]:
    return db.exec(select(Products).offset(skip).limit(limit)).all()


def update_product(db: Session, productcode: str, updates: dict) -> Optional[Products]:
    db_product = db.get(Products, productcode)
    if not db_product:
        return None

    for key, value in updates.items():
        setattr(db_product, key, value)

    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


def delete_product(db: Session, productcode: str) -> bool:
    db_product = db.get(Products, productcode)
    if not db_product:
        return False

    db.delete(db_product)
    db.commit()
    return True
