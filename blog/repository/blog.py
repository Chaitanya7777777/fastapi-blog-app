from blog import models, schema
from sqlalchemy.orm import Session
from fastapi import HTTPException,status

def get_all(db:Session):
    blogs=db.query(models.Blog).all()
    return blogs

def create(request:schema.Blog,db:Session):
    new_blog=models.Blog(title=request.title, body=request.body, user_id=1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

def destroy(id:int,db:Session):
    blog=db.query(models.Blog).filter(models.Blog.id==id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Blog with this id {id} is not available")
    blog.delete(synchronize_session=False)
    db.commit()
    return None

def update(id:int,request:schema.UpdateBlog,db:Session):
    blog=db.query(models.Blog).filter(models.Blog.id==id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"blog with the id {id} is not available")
    if request.title is not None:
        blog.update({'title':request.title})
    if request.body is not None:
        blog.update({'body':request.body})
    db.commit()
    return 'updated successfully'

def show(id:int,db:Session):
    blogs=db.query(models.Blog).filter(models.Blog.id==id).first()
    if not blogs:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Blog with the id {id} is not available ")
        # if using this , make sure to import Response from fastapi and then define response:Response in parameters
        # response.status_code=status.HTTP_404_NOT_FOUND
        # return {"details":f"Blog with the id {id} is not available"}
    return blogs