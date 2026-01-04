# from pydantic import BaseModel
# from typing import List

# # -------- BLOG --------
# class Blog(BaseModel):
#     title: str
#     body: str
#     user_id: int   # IMPORTANT (foreign key)

# # -------- USER --------
# class User(BaseModel):
#     name: str
#     email: str
#     password: str

# class ShowUser(BaseModel):
#     name: str
#     email: str

#     class Config:
#         orm_mode = True

# # -------- RESPONSE --------
# class showBlog(BaseModel):
#     title: str
#     body: str
#     creator: ShowUser   # relationship field

#     class Config:
#         orm_mode = True

from pydantic import BaseModel
from typing import List

# ---------- BLOG INPUT ----------
class Blog(BaseModel):
    title: str
    body: str
    user_id: int
    
    class Config:
        orm_mode = True


# ---------- USER INPUT ----------
class User(BaseModel):
    name: str
    email: str
    password: str


# ---------- USER RESPONSE ----------
class ShowUser(BaseModel):
    name: str
    email: str

    class Config:
        orm_mode = True


# ---------- BLOG RESPONSE ----------
class ShowBlog(BaseModel):
    title: str
    body: str
    creator: ShowUser

    class Config:
        orm_mode = True

class Login(BaseModel):
    username: str
    password: str
    
# ---------- TOKEN RESPONSE ----------
class Token(BaseModel):
    access_token: str
    token_type: str
    
class TokenData(BaseModel):
    email: str | None = None