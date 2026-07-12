from fastapi import FastAPI
from app.models import create_tables
from app.routers import student, teacher, course

app = FastAPI()
create_tables()


app.include_router(student.router)
app.include_router(teacher.router)
app.include_router(course.router)