from sqlmodel import create_engine, Session, SQLModel
from dotenv import load_dotenv
import os

# from app.core.logger import logger

# load_dotenv()
load_dotenv(dotenv_path='app/.db-env')
# load_dotenv(dotenv_path='.db-env')

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME")

DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# logger.info
print('*'*100)
print((f"DATABASE_URL={DATABASE_URL}"))
print(f"DB_USER={DB_USER}")
print('*'*100)
# echo=True for SQL logging in development; set to False in production
engine = create_engine(DATABASE_URL, echo=True, pool_pre_ping=True)

def get_session():
    with Session(engine) as session:
        yield session

def creata_tables():
    from models import ProductLines, Products  # 
    SQLModel.metadata.create_all(engine)


# creata_tables()