from pydantic import BaseModel

class BookInfo(BaseModel):
    title: str
    author: str
    genre: str
    publication_year: int
    rating: float