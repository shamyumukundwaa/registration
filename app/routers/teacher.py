from fastapi import APIRouter
from app.schemas.teacher import Teacher
from app.repositories.teacher import (
    add_teachers,
    get_teachers,
    get_teacher,
    update_teacher,
    delete_teacher,
)

router = APIRouter(prefix="/teachers", tags=["teachers"])


@router.get("/teacher")
def list_teachers_end():
    teachers = get_teachers()
    return teachers


@router.get("/teachers/{id}")
def teacher_details_end(id: int):
    teacher = get_teacher(id)
    return teacher


@router.put("/teachers/{id}")
def update_teacher_end(id: int, teacher: Teacher):
    update_teacher(
        id,
        teacher.name,
        teacher.phone_number,
        teacher.email,
        teacher.department,
        teacher.teacher_id,
    )
    return {"message": "Teacher registered", "teacher": teacher}


@router.delete("/teachers/{id}")
def delete_teacher_end(id: int):
    delete_teacher(id)
    return {"message": "Teacher deleted"}


@router.post("/teachers")
def register_teachers_end(teacher: Teacher):
    add_teachers(
        teacher.name,
        teacher.phone_number,
        teacher.email,
        teacher.department,
        teacher.teacher_id,
    )
    return {"message": "Teacher registered successfully", "teacher": teacher}
