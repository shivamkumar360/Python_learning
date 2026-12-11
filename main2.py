from fastapi import FastAPI,Header
from typing import Optional
from pydantic import BaseModel

app=FastAPI()

@app.get('/')
def read_root():
    return {"message":"hello, api is working"}

@app.get('/greet')
def greet_name(name:Optional[str]="user",age:int=0):
    return {"message":f"hello {name}","age":age}

class createbook(BaseModel):
    title:str
    author:str

@app.post('/create_book')
def create_book(book_data:createbook):
    return {
        "title":book_data.title,
        "author":book_data.author
        }

@app.get('/get_headers')
def get_headers(accept:str=Header(None),content_type:str=Header(None),user_agent:str=Header(None),host:str=Header(None)):
    request_h={}
    request_h["Accept"]=accept
    request_h["Content-type"]=content_type
    request_h["User-agent"]=user_agent
    request_h["Host"]=host
    return request_h