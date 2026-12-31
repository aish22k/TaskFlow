from  sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import setting
engine=create_engine(
    setting.DATABASE_URL,
    pool_logging_name=True
)

SessionLocal=sessionmaker(
    bind=engine
)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
