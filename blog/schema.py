from pydantic import BaseModel
from typing import Optional
class BlogBase(BaseModel):
    title:str
    body:str
class UpdateBlog(BaseModel):
    title:Optional[str]=None
    body:Optional[str]=None

class User(BaseModel):
    name:str
    email:str
    password:str

class Blog(BlogBase):
    class Config:
        from_attributes=True
class ShowUser(BaseModel):
    name:str
    email:str
    blogs:list[Blog]=[]
    class Config:
        from_attributes=True

class ShowBlog(BaseModel):
    title:str
    body:str
    creator:ShowUser
    class Config:
        from_attributes=True

class Login(BaseModel):
    username:str
    password:str

class Token(BaseModel):
    access_token:str
    token_type:str

class TokenData(BaseModel):
    username:Optional[str]=None