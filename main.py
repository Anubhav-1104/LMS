from fastapi import FastAPI , APIRouter
from database import engine
from Models import studentModel
from Routers import student , auth

app = FastAPI(title=['Library Management System'])

# Connection Here
studentModel.Base.metadata.create_all(bind = engine)


@app.get('/')
def root():
    return {"message":'Hello Students'}


# Routers
app.include_router(student.router)
app.include_router(auth.router)

