from fastapi import APIRouter,Depends,status,HTTPException
from blog import schema,models
from blog.database import get_db
from sqlalchemy.orm import Session
from blog.repository import user
router=APIRouter(
    prefix="/user",
    tags=["user"]
)

@router.post("",status_code=status.HTTP_201_CREATED,response_model=schema.ShowUser)
def create_user(request:schema.User,db:Session=Depends(get_db)):
    return user.create(request,db)

@router.get("/{id}",response_model=schema.ShowUser)
def get_user(id:int,db:Session=Depends(get_db)):
    return user.show(id,db)
