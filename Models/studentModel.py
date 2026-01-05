from database import Base
from sqlalchemy import Integer , Column , TIMESTAMP , String , text , Float

class StudentDB(Base):
    __tablename__ = "students"

    id = Column(Integer , primary_key=True , nullable=False)
    name = Column(String , nullable = False)
    email = Column(String , nullable=False)
    password = Column(String , nullable=False)
    course = Column(String , nullable=False)
    issued_books = Column(Integer , nullable=False , default=0)
    issued_date = Column(TIMESTAMP(timezone=True) , nullable=True)
    fine = Column(Float , nullable=False , default=0.0)
    submit_date = Column(TIMESTAMP(timezone=True) , nullable=True)
    created_at = Column(TIMESTAMP(timezone=True) , nullable=False , server_default=text('now()'))


class LibraryDB(Base):
    __tablename__ = "library"

    id = Column(Integer , primary_key=True , nullable=False)
    total_books = Column(Integer , nullable=False )
    collected_fine = Column(Float , nullable=False , default=0.0)

