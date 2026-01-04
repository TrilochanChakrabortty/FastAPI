# from fastapi import FastAPI, Depends, HTTPException
# from sqlalchemy.orm import Session
# from passlib.context import CryptContext

# from . import schemas, models
# from .database import engine, SessionLocal

# app = FastAPI()

# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# models.Base.metadata.create_all(bind=engine)

# # Dependency
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# # ---------------- BLOGS ----------------

# @app.post("/blogs", response_model=schemas.showBlog, tags=["blogs"])
# def create_blog(request: schemas.Blog, db: Session = Depends(get_db)):
#     new_blog = models.blog(
#         title=request.title,
#         body=request.body,
#         user_id=request.user_id
#     )
#     db.add(new_blog)
#     db.commit()
#     db.refresh(new_blog)
#     return new_blog

# @app.get("/blogs", response_model=list[schemas.showBlog], tags=["blogs"])
# def get_all_blogs(db: Session = Depends(get_db)):
#     return db.query(models.blog).all()

# @app.get("/blogs/{id}", response_model=schemas.showBlog, tags=["blogs"])
# def get_blog_by_id(id: int, db: Session = Depends(get_db)):
#     blog = db.query(models.blog).filter(models.blog.id == id).first()
#     if not blog:
#         raise HTTPException(status_code=404, detail="Blog not found")
#     return blog

# @app.put("/blogs/{id}", tags=["blogs"])
# def update_blog(id: int, request: schemas.Blog, db: Session = Depends(get_db)):
#     blog = db.query(models.blog).filter(models.blog.id == id)
#     if not blog.first():
#         raise HTTPException(status_code=404, detail="Blog not found")

#     blog.update(request.dict())
#     db.commit()
#     return {"message": "Blog updated"}

# @app.delete("/blogs/{id}", tags=["blogs"])
# def delete_blog(id: int, db: Session = Depends(get_db)):
#     blog = db.query(models.blog).filter(models.blog.id == id).first()
#     if not blog:
#         raise HTTPException(status_code=404, detail="Blog not found")

#     db.delete(blog)
#     db.commit()
#     return {"message": "Blog deleted"}

# # ---------------- USERS ----------------

# @app.post("/blogs", response_model=schemas.showBlog, tags=["blogs"])
# def create_blog(request: schemas.Blog, db: Session = Depends(get_db)):
#     user = db.query(models.User).filter(models.User.id == request.user_id).first()
#     if not user:
#         raise HTTPException(status_code=400, detail="Invalid user_id")

#     new_blog = models.blog(
#         title=request.title,
#         body=request.body,
#         user_id=request.user_id
#     )

#     db.add(new_blog)
#     db.commit()
#     db.refresh(new_blog)

#     return new_blog



# @app.get("/users/{id}", response_model=schemas.ShowUser, tags=["users"])
# def get_user_by_id(id: int, db: Session = Depends(get_db)):
#     user = db.query(models.User).filter(models.User.id == id).first()
#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")
#     return user

from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from passlib.context import CryptContext
from . import models, schemas
from .database import engine, SessionLocal
from .routers import blog, user, authentication
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

models.Base.metadata.create_all(bind=engine)


app.include_router(authentication.router)
app.include_router(blog.router)
app.include_router(user.router)


# ================== BLOGS ==================

# @app.post("/blogs", response_model=schemas.ShowBlog, tags=["blogs"])
# def create_blog(request: schemas.Blog, db: Session = Depends(get_db)):
#     # Validate user exists
#     user = db.query(models.User).filter(models.User.id == request.user_id).first()
#     if not user:
#         raise HTTPException(status_code=400, detail="Invalid user_id")

#     new_blog = models.Blog(
#         title=request.title,
#         body=request.body,
#         user_id=request.user_id
#     )

#     db.add(new_blog)
#     db.commit()
#     db.refresh(new_blog)

#     # Eager-load creator
#     blog = (
#         db.query(models.Blog)
#         .options(joinedload(models.Blog.creator))
#         .filter(models.Blog.id == new_blog.id)
#         .first()
#     )

#     return blog


# @app.get("/blogs", response_model=list[schemas.ShowBlog], tags=["blogs"])
# def get_all_blogs(db: Session = Depends(get_db)):
#     blogs = db.query(models.Blog).all()
#     return blogs
    # return (
    #     db.query(models.Blog)
    #     .options(joinedload(models.Blog.creator))
    #     .all()
    # )


# @app.get("/blogs/{id}", response_model=schemas.ShowBlog, tags=["blogs"])
# def get_blog_by_id(id: int, db: Session = Depends(get_db)):
#     blog = (
#         db.query(models.Blog)
#         .options(joinedload(models.Blog.creator))
#         .filter(models.Blog.id == id)
#         .first()
#     )

#     if not blog:
#         raise HTTPException(status_code=404, detail="Blog not found")

#     return blog


# @app.put("/blogs/{id}", tags=["blogs"])
# def update_blog(id: int, request: schemas.Blog, db: Session = Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.id == id).first()

#     if not blog:
#         raise HTTPException(status_code=404, detail="Blog not found")

#     blog.title = request.title
#     blog.body = request.body
#     blog.user_id = request.user_id

#     db.commit()
#     return {"message": "Blog updated"}


# @app.delete("/blogs/{id}", tags=["blogs"])
# def delete_blog(id: int, db: Session = Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.id == id).first()

#     if not blog:
#         raise HTTPException(status_code=404, detail="Blog not found")

#     db.delete(blog)
#     db.commit()
#     return {"message": "Blog deleted"}


# ================== USERS ==================

# @app.post("/users", response_model=schemas.ShowUser, tags=["users"])
# def create_user(request: schemas.User, db: Session = Depends(get_db)):
#     hashed_password = pwd_context.hash(request.password)

#     new_user = models.User(
#         name=request.name,
#         email=request.email,
#         password=hashed_password
#     )

#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)

#     return new_user


# @app.get("/users/{id}", response_model=schemas.ShowUser, tags=["users"])
# def get_user_by_id(id: int, db: Session = Depends(get_db)):
#     user = db.query(models.User).filter(models.User.id == id).first()

#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")

#     return user
