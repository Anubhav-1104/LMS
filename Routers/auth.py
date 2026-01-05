from fastapi import HTTPException , status , Depends , APIRouter
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from Models import studentModel
from database import get_db
from sqlalchemy.orm import Session
from Utils import hashPassword
from Routers import oauth

router = APIRouter(
    tags=['Authentication']
)


@router.post('/login' , status_code=status.HTTP_200_OK)
def signin(user_credentials:OAuth2PasswordRequestForm = Depends() , db:Session = Depends(get_db)):
     # username
    #password
    student = db.query(studentModel.StudentDB).filter(studentModel.StudentDB.email == user_credentials.username).first()
    if not student:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN , detail='Invalid Credentials')
    if not hashPassword.verify(user_credentials.password , student.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN , detail='Invalid Credentials')
    
    # create a Token
    # and return token

    access_token = oauth.create_access_token(data={
        "id":student.id
    })

    return {'access_token':access_token , "token_type":"bearer"}