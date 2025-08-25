# app/crud/productline_crud.py

from sqlmodel import Session, select
from app.db.models import ProductLines
from typing import Optional, List


def create_product_line(db: Session, line: ProductLines) -> ProductLines:
    db.add(line)
    db.commit()
    db.refresh(line)
    return line


def get_product_line(db: Session, productline: str) -> Optional[ProductLines]:
    return db.get(ProductLines, productline)


def get_all_product_lines(db: Session, skip: int = 0, limit: int = 100) -> List[ProductLines]:
    return db.exec(select(ProductLines).offset(skip).limit(limit)).all()


def update_product_line(db: Session, productline: str, updates: dict) -> Optional[ProductLines]:
    db_line = db.get(ProductLines, productline)
    if not db_line:
        return None

    for key, value in updates.items():
        setattr(db_line, key, value)

    db.add(db_line)
    db.commit()
    db.refresh(db_line)
    return db_line


def delete_product_line(db: Session, productline: str) -> bool:
    db_line = db.get(ProductLines, productline)
    if not db_line:
        return False

    db.delete(db_line)
    db.commit()
    return True
