from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Body
from pydantic import BaseModel

from database import (
    create_all_tables,
    add_student,
    get_students,
    delete_student,
    add_teacher,
    get_teachers,
    delete_teacher,
    get_courses,
    add_course,
    delete_course,
    update_student_patch,
    update_student_put,
    update_teacher_patch,
    update_teacher_put,
    update_course_patch,
    update_course_put,
)


# Safe lifespan event context manager for database connection tasks
@asynccontextmanager
async def lifespan(app: FastAPI):
    create_all_tables()
    yield


app = FastAPI(lifespan=lifespan)


# --- Pydantic Validation Schemas ---


class Student(BaseModel):
    name: str
    age: int
    email: str
    country: str
    id_number: int


class Teacher(BaseModel):
    name: str
    department: str
    email: str
    subject: str
    employee_id: str


class Course(BaseModel):
    course_name: str
    department: str
    course_teacher: str
    enrolled_students: int
    course_credits: int


# --- Base Route ---


@app.get("/")
def home():
    return {"message": "welcome to my API server"}


# --- Student Routes ---


@app.get("/students")
def list_students():
    return get_students()


@app.post("/students")
def register_student(student: Student):
    add_student(
        student.name, student.age, student.email, student.country, student.id_number
    )
    return {"message": "student registered", "student": student}


@app.delete("/students/{student_id}")
def remove_student(student_id: int):
    deleted = delete_student(student_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": f"Student with ID {student_id} successfully deleted"}


@app.put("/students/{student_id}")
def edit_student_full(student_id: int, student: Student):
    updated = update_student_put(
        student_id,
        student.name,
        student.age,
        student.email,
        student.country,
        student.id_number,
    )
    if not updated:
        raise HTTPException(status_code=404, detail="Student not found")
    return {
        "message": f"Student with ID {student_id} fully updated",
        "student": student,
    }


@app.patch("/students/{student_id}")
def edit_student_partial(student_id: int, student_data: dict = Body(...)):
    if not student_data:
        raise HTTPException(status_code=400, detail="No fields provided for update")

    updated = update_student_patch(student_id, **student_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Student not found")
    return {
        "message": f"Student with ID {student_id} partially updated",
        "updated_fields": student_data,
    }


# --- Teacher Routes ---


@app.get("/teachers")
def list_teachers():
    return get_teachers()


@app.post("/teachers")
def register_teacher(teacher: Teacher):
    add_teacher(
        teacher.name,
        teacher.department,
        teacher.email,
        teacher.subject,
        teacher.employee_id,
    )
    return {"message": "teacher registered", "teacher": teacher}


@app.delete("/teachers/{teacher_id}")
def remove_teacher(teacher_id: int):
    deleted = delete_teacher(teacher_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return {"message": f"Teacher with ID {teacher_id} successfully deleted"}


@app.put("/teachers/{teacher_id}")
def edit_teacher_full(teacher_id: int, teacher: Teacher):
    updated = update_teacher_put(
        teacher_id,
        teacher.name,
        teacher.department,
        teacher.email,
        teacher.subject,
        teacher.employee_id,
    )
    if not updated:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return {
        "message": f"Teacher with ID {teacher_id} fully updated",
        "teacher": teacher,
    }


@app.patch("/teachers/{teacher_id}")
def edit_teacher_partial(teacher_id: int, teacher_data: dict = Body(...)):
    if not teacher_data:
        raise HTTPException(status_code=400, detail="No fields provided for update")

    updated = update_teacher_patch(teacher_id, **teacher_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return {
        "message": f"Teacher with ID {teacher_id} partially updated",
        "updated_fields": teacher_data,
    }


# --- Course Routes ---


@app.get("/courses")
def list_courses():
    return get_courses()


@app.post("/courses")
def register_course(course: Course):
    add_course(
        course.course_name,
        course.department,
        course.course_teacher,
        course.enrolled_students,
        course.course_credits,
    )
    return {"message": "course registered", "course": course}


@app.delete("/courses/{course_id}")
def remove_course(course_id: int):
    deleted = delete_course(course_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Course not found")
    return {"message": f"Course with ID {course_id} successfully deleted"}


@app.put("/courses/{course_id}")
def edit_course_full(course_id: int, course: Course):
    updated = update_course_put(
        course_id,
        course.course_name,
        course.department,
        course.course_teacher,
        course.enrolled_students,
        course.course_credits,
    )
    if not updated:
        raise HTTPException(status_code=404, detail="Course not found")
    return {"message": f"Course with ID {course_id} fully updated", "course": course}


@app.patch("/courses/{course_id}")
def edit_course_partial(course_id: int, course_data: dict = Body(...)):
    if not course_data:
        raise HTTPException(status_code=400, detail="No fields provided for update")

    updated = update_course_patch(course_id, **course_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Course not found")
    return {
        "message": f"Course with ID {course_id} partially updated",
        "updated_fields": course_data,
    }
