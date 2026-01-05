from jose import jwt , JWTError
from fastapi import HTTPException , status , Depends
from sqlalchemy.orm import Session
from config import settings
from database import get_db
from Models import studentModel
from datetime import datetime , timedelta
from Schemas import student
from fastapi.security import OAuth2PasswordBearer


oauth_scheme = OAuth2PasswordBearer(tokenUrl='login')

SECRET_KEY = settings.secret_key
ALGORITHM = settings.algorithm
ACCESS_TOKEN_EXPIRATION_TIME = settings.access_token_expire_minutes

# This is only for creating_token
def create_access_token(data:dict): 
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRATION_TIME)
    to_encode.update({'exp':expire})

    encoded_jwt = jwt.encode(to_encode , SECRET_KEY , algorithm=ALGORITHM)
    return encoded_jwt

def verify_token(token:str , credentials_exception):
    try:
        payload = jwt.decode(token , SECRET_KEY , algorithms=[ALGORITHM])
        id:str = payload.get("id")
        if id is None:
            raise credentials_exception
        token_data = student.TokenData(id=id)
    except JWTError:
        raise credentials_exception
    return token_data


def get_current_user(token:str = Depends(oauth_scheme) , db:Session = Depends(get_db)):
    print(token)
    credentials_exception = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail='Could not Validate credentials' , headers={"WWW-Authenticate":"Bearer"})
    token = verify_token(token , credentials_exception)
    student = db.query(studentModel.StudentDB).filter(studentModel.StudentDB.id == token.id).first()
    return student