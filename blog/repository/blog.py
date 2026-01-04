from sqlalchemy.orm import Session, joinedload
from fastapi import Depends, HTTPException
from blog import database, models, schemas


def get_all_blogs(db: Session = Depends(database.get_db)):
    blogs = db.query(models.Blog).all()
    return blogs

def post_blog(request: schemas.Blog, db: Session = Depends(database.get_db)):
    user = db.query(models.User).filter(models.User.id == request.user_id).first()
    if not user:
        raise HTTPException(status_code=400, detail="Invalid user_id")

    new_blog = models.Blog(
        title=request.title,
        body=request.body,
        user_id=request.user_id
    )

    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)

    # Eager-load creator
    blog = (
        db.query(models.Blog)
        .options(joinedload(models.Blog.creator))
        .filter(models.Blog.id == new_blog.id)
        .first()
    )

    return blog

def get_blog_by_id(id: int, db: Session = Depends(database.get_db)):
    blog = (
        db.query(models.Blog)
        .options(joinedload(models.Blog.creator))
        .filter(models.Blog.id == id)
        .first()
    )

    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")

    return blog

def update_blog(id: int, request: schemas.Blog, db: Session = Depends(database.get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()

    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")

    blog.title = request.title
    blog.body = request.body
    blog.user_id = request.user_id

    db.commit()
    return {"message": "Blog updated"}

def delete_blog(id: int, db: Session = Depends(database.get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()

    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")

    db.delete(blog)
    db.commit()
    return {"message": "Blog deleted"}