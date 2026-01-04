# from sqlalchemy import Column, Integer, String, ForeignKey
# from blog.database import Base
# from sqlalchemy.orm import relationship

# class blog(Base):
#     __tablename__ = "blogs"
#     id=Column(Integer, primary_key=True, index=True)
#     title=Column(String)
#     body=Column(String)
#     user_id=Column(Integer, ForeignKey("users.id"), nullable=False)
#     creator = relationship("User", back_populates="blogs")
    
# class User(Base):
#     __tablename__ = "users"
#     id=Column(Integer, primary_key=True, index=True)
#     name=Column(String)
#     email=Column(String, unique=True, index=True)
#     password=Column(String)
#     blogs = relationship("blog", back_populates="creator")

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    password = Column(String)

    blogs = relationship("Blog", back_populates="creator")


class Blog(Base):
    __tablename__ = "blogs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    body = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    creator = relationship("User", back_populates="blogs")
