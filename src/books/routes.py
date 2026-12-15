from fastapi import APIRouter,status
from fastapi.exceptions import HTTPException
from sqlalchemy.exc import IntegrityError
from typing import List
#from src.books.book_data import books
from src.books.schemas import Book,Bookupdate,BookCreate
from sqlalchemy.orm import Session
from fastapi import Depends
from src.db_session import get_session
from src.models import BookModel



# FastAPI provides APIRouter to organize endpoints into separate groups.

book_router=APIRouter()


@book_router.get('/books',response_model=List[Book]) 
def get_all_books(session:Session=Depends(get_session)):
    books=session.query(BookModel).all()
    return books

# @book_router.post('/books',status_code=status.HTTP_201_CREATED) # status code 
# def create_book(book_data:Book)->dict:
#     new_book=book_data.model_dump()
#     books.append(new_book)
#     return new_book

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

# @book_router.get('/books/{book_id}')
# def get_a_book(book_id:int)->dict:
#     for b in books:
#         if b["id"]==book_id:
#             return b
#     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="book not found")

@book_router.get('/books/{book_id}',response_model=Book)
def get_book(book_id:int,session:Session=Depends(get_session)):

    book=session.query(BookModel).filter(BookModel.id==book_id).first()
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book not found")
    
    return book

# @book_router.patch('/books/{book_id}') # status code 
# def update_book(book_id:int,book_metadata:Bookupdate)->dict:
#     for b in books:
#         if b["id"]==book_id:
#             b["title"]=book_metadata.title
#             b["publisher"]=book_metadata.publisher
#             b["page_count"]=book_metadata.page_count
#             b["author"] = book_metadata.author
#             b["language"]=book_metadata.language
#             return b
#     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="book not found")


@book_router.patch('/books/{book_id}',response_model=Book)
def update_book(book_id:int,book_data: Bookupdate,session:Session=Depends(get_session)):

    book=session.query(BookModel).filter(BookModel.id==book_id).first()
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




# @book_router.delete('/books/{book_id}',status_code=status.HTTP_204_NO_CONTENT) # status code 
# def delete_book(book_id:int):
#     for b in books:
#         if b["id"]==book_id:
#             books.remove(b)
#             return {}
#     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="book not found")

@book_router.delete('/books/{book_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id:int,session:Session=Depends(get_session)):
    book=session.query(BookModel).filter(BookModel.id==book_id).first()

    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="book not found")

    session.delete(book)
    session.commit()
   # return Response(status_code=status.HTTP_204_NO_CONTENT)