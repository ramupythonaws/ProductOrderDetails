# app/api/v1/endpoints/__init__.py

from fastapi import APIRouter
from .products import router as products_router
from .productlines import router as productlines_router
from .auth import router as auth_router
from .users import router as users_router

router = APIRouter()

router.include_router(products_router)
router.include_router(productlines_router)
router.include_router(users_router)
router.include_router(auth_router)
