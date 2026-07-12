from fastapi import APIRouter
from app.schemas.course import Course
from app.repositories.course import (
    add_courses,
    get_courses,
    get_course,
    update_course,
    delete_course,
)

router = APIRouter(prefix="/course", tags=["course"])


@router.get("")
def list_courses_end():
    courses = get_courses()
    return courses


@router.get("/course/{id}")
def course_details_end(id: int):
    course = get_course(id)
    return course


@router.put("/courses/{id}")
def update_courses_end(id: int, course: Course):
    update_course(
        id,
        course.name,
        course.description,
        course.department,
        course.credits,
        course.course_id,
    )
    return {"message": "Course registered", "course": course}


@router.delete("/courses/{id}")
def delete_course_end(id: int):
    delete_course(id)
    return {"message": "Course deleted"}


@router.post("/courses")
def register_course_end(course: Course):
    add_courses(
        course.name,
        course.description,
        course.department,
        course.credits,
        course.course_id,
    )
    return {"message": "course registered successfully", "course": course}
