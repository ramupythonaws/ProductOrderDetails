
# app/main.py

from fastapi import FastAPI
from app.api.v1.endpoints import router as v1_router

from app.core.logger import logger
from app.db.database import creata_tables
# from app.middleware.auth_middleware import AuthMiddleware
# from app.middleware.auth_middleware import AuthMiddleware

app = FastAPI()

# @app.on_event("startup")
# def on_startup():
#     logger.info("Initializing DB and creating tables (if needed)...")
#     creata_tables()

# app.add_middleware(AuthMiddleware)
app.include_router(v1_router, prefix="/api/v1")

