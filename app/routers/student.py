from fastapi import APIRouter
from app.schemas.student import Student
from app.repositories.student import (
    add_students,
    get_students,
    get_student,
    update_student,
    delete_student,
)

router = APIRouter(prefix="/students", tags=["students"])


@router.get("")
def list_students_end():
    students = get_students()
    return students


@router.get("/students/{id}")
def student_details_end(id_number: int):
    student = get_student(id_number)
    return student


@router.put("/students/{id}")
def update_student_end(id: int, student: Student):
    update_student(
        id, student.name, student.age, student.email, student.country, student.id_number
    )
    return {"message": "student registered", "student": student}


@router.delete("/students/{id}")
def delete_student_end(id: int):
    delete_student(id)
    return {"message": "student deleted"}


@router.post("/students")
def register_student_end(student: Student):
    add_students(
        student.name, student.age, student.email, student.country, student.id_number
    )
    return {"message": "Student registered successfully", "student": student}
