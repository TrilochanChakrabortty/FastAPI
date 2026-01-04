from urllib import request
from fastapi import APIRouter, Depends, HTTPException
from .. import schemas, database, models
from sqlalchemy.orm import Session, joinedload
from passlib.context import CryptContext
from ..repository import user

from blog import schemas

router = APIRouter(
    tags=["Users"]
)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
@router.post("/users", response_model=schemas.ShowUser)
def create_user(request: schemas.User, db: Session = Depends(database.get_db)):
    return user.create_user(request, db)



@router.get("/users/{id}", response_model=schemas.ShowUser)
def get_user_by_id(id: int, db: Session = Depends(database.get_db)):
    return user.get_user_by_id(id, db)
    