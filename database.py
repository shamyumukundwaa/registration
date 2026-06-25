import sqlite3
from contextlib import contextmanager

sqlite_file_name = "school.db"


@contextmanager
def get_connection():
    connection = sqlite3.connect(sqlite_file_name)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()


def create_all_tables():
    """Fixed name mismatch from create_table to create_all_tables"""
    with get_connection() as connection:
        connection.execute("""CREATE TABLE IF NOT EXISTS students (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            name TEXT NOT NULL,
                            age INTEGER NOT NULL,
                            email TEXT NOT NULL,
                            country TEXT NOT NULL,
                            id_number INTEGER NOT NULL
                            )""")

        connection.execute("""CREATE TABLE IF NOT EXISTS teachers (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            name TEXT NOT NULL,
                            department TEXT NOT NULL,
                            email TEXT NOT NULL,
                            subject TEXT NOT NULL,
                            employee_id TEXT NOT NULL
                        ) """)

        connection.execute("""CREATE TABLE IF NOT EXISTS courses (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            course_name TEXT NOT NULL,
                            department TEXT NOT NULL,
                            course_teacher TEXT NOT NULL,
                            enrolled_students INTEGER NOT NULL,
                            course_credits INTEGER NOT NULL
                        ) """)


# --- Student Operations ---


def add_student(name, age, email, country, id_number):
    with get_connection() as connection:
        connection.execute(
            "INSERT INTO students (name, age, email, country, id_number) VALUES (?,?,?,?,?)",
            (name, age, email, country, id_number),
        )


def get_students():
    with get_connection() as connection:
        rows = connection.execute("SELECT * FROM students").fetchall()
        return [dict(row) for row in rows]


def delete_student(student_id: int) -> bool:
    with get_connection() as connection:
        cursor = connection.execute("DELETE FROM students WHERE id = ?", (student_id,))
        return cursor.rowcount > 0


def update_student_put(
    student_id: int, name: str, age: int, email: str, country: str, id_number: int
) -> bool:
    with get_connection() as connection:
        cursor = connection.execute(
            """UPDATE students
               SET name = ?, age = ?, email = ?, country = ?, id_number = ?
               WHERE id = ?""",
            (name, age, email, country, id_number, student_id),
        )
        return cursor.rowcount > 0


def update_student_patch(student_id: int, **kwargs) -> bool:
    if not kwargs:
        return False
    set_clause = ", ".join([f"{key} = ?" for key in kwargs.keys()])
    values = list(kwargs.values()) + [student_id]
    with get_connection() as connection:
        cursor = connection.execute(
            f"UPDATE students SET {set_clause} WHERE id = ?", values
        )
        return cursor.rowcount > 0


# --- Teacher Operations ---


def add_teacher(name, department, email, subject, employee_id):
    with get_connection() as connection:
        connection.execute(
            "INSERT INTO teachers (name, department, email, subject, employee_id) VALUES (?,?,?,?,?)",
            (name, department, email, subject, employee_id),
        )


def get_teachers():
    with get_connection() as connection:
        rows = connection.execute("SELECT * FROM teachers").fetchall()
        return [dict(row) for row in rows]


def delete_teacher(teacher_id: int) -> bool:
    with get_connection() as connection:
        cursor = connection.execute("DELETE FROM teachers WHERE id = ?", (teacher_id,))
        return cursor.rowcount > 0


def update_teacher_put(
    teacher_id: int,
    name: str,
    department: str,
    email: str,
    subject: str,
    employee_id: str,
) -> bool:
    with get_connection() as connection:
        cursor = connection.execute(
            """UPDATE teachers
               SET name = ?, department = ?, email = ?, subject = ?, employee_id = ?
               WHERE id = ?""",
            (name, department, email, subject, employee_id, teacher_id),
        )
        return cursor.rowcount > 0


def update_teacher_patch(teacher_id: int, **kwargs) -> bool:
    if not kwargs:
        return False
    set_clause = ", ".join([f"{key} = ?" for key in kwargs.keys()])
    values = list(kwargs.values()) + [teacher_id]
    with get_connection() as connection:
        cursor = connection.execute(
            f"UPDATE teachers SET {set_clause} WHERE id = ?", values
        )
        return cursor.rowcount > 0


# --- Course Operations ---


def add_course(
    course_name, department, course_teacher, enrolled_students, course_credits
):
    with get_connection() as connection:
        connection.execute(
            "INSERT INTO courses (course_name, department, course_teacher, enrolled_students, course_credits) VALUES (?,?,?,?,?)",
            (
                course_name,
                department,
                course_teacher,
                enrolled_students,
                course_credits,
            ),
        )


def get_courses():
    with get_connection() as connection:
        rows = connection.execute("SELECT * FROM courses").fetchall()
        return [dict(row) for row in rows]


def delete_course(course_id: int) -> bool:
    with get_connection() as connection:
        cursor = connection.execute("DELETE FROM courses WHERE id = ?", (course_id,))
        return cursor.rowcount > 0


def update_course_put(
    course_id: int,
    course_name: str,
    department: str,
    course_teacher: str,
    enrolled_students: int,
    course_credits: int,
) -> bool:
    with get_connection() as connection:
        cursor = connection.execute(
            """UPDATE courses
               SET course_name = ?, department = ?, course_teacher = ?, enrolled_students = ?, course_credits = ?
               WHERE id = ?""",
            (
                course_name,
                department,
                course_teacher,
                enrolled_students,
                course_credits,
                course_id,
            ),
        )
        return cursor.rowcount > 0


def update_course_patch(course_id: int, **kwargs) -> bool:
    if not kwargs:
        return False
    set_clause = ", ".join([f"{key} = ?" for key in kwargs.keys()])
    values = list(kwargs.values()) + [course_id]
    with get_connection() as connection:
        cursor = connection.execute(
            f"UPDATE courses SET {set_clause} WHERE id = ?", values
        )
        return cursor.rowcount > 0
