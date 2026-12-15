from src.database import engine
from src.models import Base,BookModel

Base.metadata.create_all(bind=engine)
print("Database tables created successfully!")