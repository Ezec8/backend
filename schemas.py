from datetime import datetime
from pydantic import BaseModel 
from typing import List, Optional 


class CreateUser(BaseModel):
    username: str 
    email: str 
    password: str 

class UserRead(BaseModel):
    id: int 
    username: str 
    email: str 

    class Config:
        orm_mode = True 

class CreateNote(BaseModel):
    content: str 
    user_id: int 

class NoteRead(BaseModel):
    id: int 
    content: str 
    created_at: datetime 
    user: UserRead 

    class Config:
        orm_mode = True 
