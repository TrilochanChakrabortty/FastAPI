from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

# @app.get('/')
# def home():
#     return {'data':{"name":"Hii, My name is Trilochan!"}}

# @app.get('/about')
# def about():
#     return {'data':{"detials":"This is an fastapi server!"}}

@app.get("/")
def index():
    # return{'data':{"name":"Trilochan"}}
    return{'data':'Hii, My name is Trilochan!'}

@app.get("/about")
def about(limit, published: bool): # Default is True
    if published:
        return {'data':f'{limit} published blogs from the database'}
    else:
        return {'data':f'{limit} blogs from the database'}

@app.get("/about/{id}")
def about(id: int):
    return{'data':id}

class Blog(BaseModel):
    title:str 
    body:str
    published_at:Optional[bool]
    

@app.post("/about")
def create_blog(request: Blog):
    return {'data':f"Blog is created as my title {request.title}"}

@app.get("/test")
def test_api():
    return {"message": "FastAPI is connected to React!"}
