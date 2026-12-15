from datetime import datetime
from sqlalchemy import String,Integer,Text,DateTime,func
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
from sqlalchemy import UniqueConstraint
from datetime import date
from sqlalchemy import Date


class Base(DeclarativeBase):
    pass

class BookModel(Base):
    __tablename__="books"
    __table_args__ = (
        UniqueConstraint("title", "author", name="uq_book_title_author"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    author: Mapped[str] = mapped_column(String(100), nullable=False)
    publisher: Mapped[str] = mapped_column(String(100), nullable=False)
    published_date: Mapped[date] = mapped_column(Date, nullable=False)
    page_count: Mapped[int] = mapped_column(Integer, nullable=False)
    language: Mapped[str] = mapped_column(String(50), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime,server_default=func.now())