from fastapi import APIRouter,Depends,status,HTTPException
from blog import schema,models,oauth2
from typing import List
from blog.database import get_db
from sqlalchemy.orm import Session
from blog.repository import blog
router=APIRouter(
    prefix="/blog",
    tags=["blog"]
)

@router.get("",response_model=List[schema.ShowBlog])
def all(db:Session=Depends(get_db), current_user: schema.User = Depends(oauth2.get_current_user)):
    return blog.get_all(db)

@router.post("",status_code=status.HTTP_201_CREATED)
def create(request : schema.Blog, db:Session=Depends(get_db), current_user: schema.User = Depends(oauth2.get_current_user)):
    return blog.create(request,db)

@router.get("/{id}",response_model=schema.ShowBlog)
def show(id,db:Session=Depends(get_db),current_user: schema.User = Depends(oauth2.get_current_user)):
    return blog.show(id,db)

@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete(id:int,db:Session=Depends(get_db), current_user: schema.User = Depends(oauth2.get_current_user)):
    return blog.destroy(id,db)

@router.put("/{id}",status_code=status.HTTP_202_ACCEPTED)
def update(id,request:schema.UpdateBlog,db:Session=Depends(get_db), current_user: schema.User = Depends(oauth2.get_current_user)):
    return blog.update(id,request,db)
