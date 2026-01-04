from fastapi import APIRouter, Depends, HTTPException
from .. import schemas, database, models, oauth2
from sqlalchemy.orm import Session, joinedload
from ..repository import blog

from blog import schemas

router = APIRouter(
    tags =["Blogs"]
)

@router.get("/blogs", response_model=list[schemas.ShowBlog])
def get_all_blogs(db: Session = Depends(database.get_db), current_user: schemas.User = Depends(oauth2.get_current_user)):
    return blog.get_all_blogs(db)

@router.post("/blogs", response_model=schemas.ShowBlog)
def create_blog(request: schemas.Blog, db: Session = Depends(database.get_db), current_user: schemas.User = Depends(oauth2.get_current_user)):
    return blog.post_blog(request, db)
    # Validate user exists
    # user = db.query(models.User).filter(models.User.id == request.user_id).first()
    # if not user:
    #     raise HTTPException(status_code=400, detail="Invalid user_id")

    # new_blog = models.Blog(
    #     title=request.title,
    #     body=request.body,
    #     user_id=request.user_id
    # )

    # db.add(new_blog)
    # db.commit()
    # db.refresh(new_blog)

    # # Eager-load creator
    # blog = (
    #     db.query(models.Blog)
    #     .options(joinedload(models.Blog.creator))
    #     .filter(models.Blog.id == new_blog.id)
    #     .first()
    # )

    # return blog

@router.get("/blogs/{id}", response_model=schemas.ShowBlog)
def get_blog_by_id(id: int, db: Session = Depends(database.get_db), current_user: schemas.User = Depends(oauth2.get_current_user)):
    return blog.get_blog_by_id(id, db)
    # blog = (
    #     db.query(models.Blog)
    #     .options(joinedload(models.Blog.creator))
    #     .filter(models.Blog.id == id)
    #     .first()
    # )

    # if not blog:
    #     raise HTTPException(status_code=404, detail="Blog not found")

    # return blog


@router.put("/blogs/{id}")
def update_blog(id: int, request: schemas.Blog, db: Session = Depends(database.get_db), current_user: schemas.User = Depends(oauth2.get_current_user)):
    return blog.update_blog(id, request, db)
    # blog = db.query(models.Blog).filter(models.Blog.id == id).first()

    # if not blog:
    #     raise HTTPException(status_code=404, detail="Blog not found")

    # blog.title = request.title
    # blog.body = request.body
    # blog.user_id = request.user_id

    # db.commit()
    # return {"message": "Blog updated"}


@router.delete("/blogs/{id}")
def delete_blog(id: int, db: Session = Depends(database.get_db), current_user: schemas.User = Depends(oauth2.get_current_user)):
    return blog.delete_blog(id, db)
    # blog = db.query(models.Blog).filter(models.Blog.id == id).first()

    # if not blog:
    #     raise HTTPException(status_code=404, detail="Blog not found")

    # db.delete(blog)
    # db.commit()
    # return {"message": "Blog deleted"}
    
@router.get("/test")
def test_api():
    return {"message": "FastAPI is connected to React!"}
