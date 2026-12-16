from fastapi import APIRouter,status,Query
from fastapi.exceptions import HTTPException
from sqlalchemy.exc import IntegrityError
from typing import List,Dict
#from src.books.book_data import books
from src.books.schemas import Book,Bookupdate,BookCreate
from sqlalchemy.orm import Session
from fastapi import Depends
from src.db_session import get_session
from src.models import BookModel
from sqlalchemy import select,func
import math
from src.books.schemas import BookSearchResponse



# FastAPI provides APIRouter to organize endpoints into separate groups.

book_router=APIRouter()


# @book_router.get('/books',response_model=List[Book]) 
# def get_all_books(session:Session=Depends(get_session)):
#     books=session.query(BookModel).all()
#     return books

# @book_router.post('/books',status_code=status.HTTP_201_CREATED) # status code 
# def create_book(book_data:Book)->dict:
#     new_book=book_data.model_dump()
#     books.append(new_book)
#     return new_book

@book_router.get('/books',response_model=List[Book]) 
def get_all_books(page:int=Query(default=1,ge=1),page_size:int=Query(default=10,ge=1,le=100),session:Session=Depends(get_session)):
    offs=(page-1)*page_size
    stmt=select(BookModel).order_by(BookModel.id).limit(page_size).offset(offs)
    books=session.scalars(stmt).all()
    return books

@book_router.post('/books',response_model=Book,status_code=status.HTTP_201_CREATED)
def create_book(book:BookCreate,session:Session=Depends(get_session)):
    new_book= BookModel(**book.model_dump())
    session.add(new_book)
    try:
        session.commit()
        session.refresh(new_book)
    except IntegrityError:
        session.rollback()
        raise HTTPException(
            status_code=409,
            detail="A book with this title and author already exists."
        )

    return new_book


@book_router.get('/books/search',response_model=BookSearchResponse)
def search_books(title:str,page:int=Query(default=1,ge=1),page_size:int=Query(default=10,ge=1,le=100),session:Session=Depends(get_session)):
    
    count_stmt = (
    select(func.count())
    .select_from(BookModel)
    .where(BookModel.title.ilike(f"%{title}%")))

    total = session.scalar(count_stmt)
    total_pages = math.ceil(total / page_size)


    offs=(page-1)*page_size
    stmt=select(BookModel).where(BookModel.title.ilike(f"%{title}%")).order_by(BookModel.id).limit(page_size).offset(offs)
    books=session.scalars(stmt).all()

    return {
    "total": total,
    "page": page,
    "page_size": page_size,
    "total_pages": total_pages,
    "books": books}


@book_router.get('/books/{book_id}',response_model=Book)
def get_book(book_id:int,session:Session=Depends(get_session)):

    

    # book=session.query(BookModel).filter(BookModel.id==book_id).first()
    book=session.get(BookModel,book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book not found")
    
    return book


@book_router.patch('/books/{book_id}',response_model=Book)
def update_book(book_id:int,book_data: Bookupdate,session:Session=Depends(get_session)):

    book=session.get(BookModel,book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book not found")
    
    update_data=book_data.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400,detail="No fields provided for update.")

    for key,value in update_data.items():
        setattr(book,key,value)



    try:
        session.commit()
        session.refresh(book)

    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=409,detail="A book with this title and author already exists.")

    return book


@book_router.delete('/books/{book_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id:int,session:Session=Depends(get_session)):
    book=session.get(BookModel,book_id)

    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="book not found")

    session.delete(book)
    session.commit()
   # return Response(status_code=status.HTTP_204_NO_CONTENT)

