import os
from sqlalchemy import create_engine,URL
from  dotenv import load_dotenv

load_dotenv()

database_url=URL.create(

    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("BOOKS_DB_NAME")

)

engine=create_engine(database_url,pool_pre_ping=True)