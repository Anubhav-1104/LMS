from pydantic import BaseModel , EmailStr 
from typing import Literal , Optional , List , Annotated
from datetime import datetime
import operator

class StudentBase(BaseModel):
    id:int
    name:str
    email:EmailStr
    password:str
    course:Literal['BCA' , 'BBA' , 'BCOM']
    issued_books:Annotated[List[int] , operator.add]
    issued_date:Annotated[List[datetime] , operator.add]
    fine:float
    created_at:datetime

class StudentUpdate(BaseModel):
    issued_books:Annotated[List[int] , operator.add]


class CreateStudent(BaseModel):
    name:str
    email:EmailStr
    password:str
    course:Literal['BCA' , 'BBA' , 'BCOM']


class StudentOut(BaseModel):
    name:str
    email:EmailStr
    course:Literal['BCA' , 'BBA' , 'BCOM']
    created_at:datetime

    class Config:
        orm_mode = True


class LibraryBase(BaseModel):
    total_books:int
    collected_fine:float


class Token(BaseModel):
    access_token:str
    token_type:str


class TokenData(BaseModel):
    id:Optional[int] = None