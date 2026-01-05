from fastapi import HTTPException , Depends , status , APIRouter
from sqlalchemy.orm import Session
from database import get_db
from Schemas import student
from Utils import hashPassword , books
from Models import studentModel
import json
from Routers import oauth


router = APIRouter(
    tags=['Students']
)

# with open('./books.json', 'r', encoding='utf-8') as book:
#     data = json.load(book)

# for entry in data.get("reading_log_entries", []):
#     print(entry["work"]["title"])

@router.post('/signup', status_code=status.HTTP_201_CREATED, response_model=student.StudentOut)
def signup(student: student.CreateStudent, db: Session = Depends(get_db)):
    try:
        # Check if user already exists (email se check karein)
        existing_student = db.query(studentModel.StudentDB).filter(
            studentModel.StudentDB.email == student.email
        ).first()
        
        if existing_student:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Student with this email already exists"
            )
        
        # Password hash karein
        hashed_password = hashPassword.hash(student.password)
        student.password = hashed_password
        
        # New student create karein
        new_student = studentModel.StudentDB(**student.dict())
        db.add(new_student)
        db.commit()
        db.refresh(new_student)
        
        return new_student
        
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    
@router.post('/borrow' , status_code=status.HTTP_200_OK)
def issue_book(current_user = Depends(oauth.get_current_user) , db:Session = Depends(get_db) ): # -> Add this book_name : str

    fine = db.query(studentModel.StudentDB.fine).filter(studentModel.StudentDB.id == current_user.id).scalar()
    issued_books = db.query(studentModel.StudentDB.issued_books).filter(studentModel.StudentDB.id == current_user.id).scalar()
    
    limit = 4

    if fine>0: 
        raise HTTPException(status_code=status.HTTP_402_PAYMENT_REQUIRED , detail=f'Pay a Amount of {fine} to proceed')
    
    if issued_books>limit:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN , detail=f'Submit your {issued_books} Books ')
    
    
    
    # book_id = books.get_book_id(book_name)
    # if not book_id:
    #     print(f'The Book {book_name} not found')
    # else:
    #     return book_id
    

    # save_changes = db.query(studentModel.StudentDB.issued_books).filter(studentModel.StudentDB.id == current_user.id).scalar()
    # save_changes.update(student.issued_books = book_id)
    # db.commit()
    return "Borrowed"
