from fastapi import FastAPI
from src.books.routes import book_router

version="v1"

app=FastAPI(version=version) #(title,description,version=version)
app.include_router(book_router) # It connects the book router to the main FastAPI application.
# can also do (book_router,prefix=f"/api/{version}/books",tags=['books'])