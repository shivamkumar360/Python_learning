from pydantic import BaseModel,ConfigDict,Field,model_validator
from typing import Optional
from datetime import date

class Book(BaseModel):
        id:int
        title: str
        author: str
        publisher:str
        published_date:date
        page_count:int
        language:str


        model_config = ConfigDict(from_attributes=True)

class BookCreate(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)
    title: str=Field(min_length=1,max_length=200)
    author: str= Field(min_length=1, max_length=100)
    publisher: str= Field(min_length=1, max_length=100)
    published_date: date
    page_count: int=Field(gt=0)
    language: str= Field(min_length=1, max_length=50)

class Bookupdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    author: Optional[str] =Field(default=None,min_length=1, max_length=100)
    publisher: Optional[str] =Field(default=None,min_length=1, max_length=100)
    published_date: Optional[date] = None
    page_count: Optional[int] = Field(default=None, gt=0)
    language: Optional[str] =Field(default=None,min_length=1, max_length=50)

    @model_validator(mode="before")
    @classmethod
    def reject_null_values(cls,data):
        if isinstance(data,dict):
                for field,value in data.items():
                        if value is None:
                                raise ValueError(f"{field} cannot be null")

        return data


class BookSearchResponse(BaseModel):
    total: int
    page: int
    page_size: int
    total_pages: int
    books: list[Book]
