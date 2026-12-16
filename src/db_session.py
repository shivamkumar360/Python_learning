from sqlalchemy.orm import sessionmaker
from src.database import engine

SessionLocal=sessionmaker(bind=engine)

def get_session():
    session=SessionLocal()
    try:
        yield session
    finally:
        session.close()
