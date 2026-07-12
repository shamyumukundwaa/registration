from pydantic import BaseModel


class Teacher(BaseModel):
    name: str
    department: str
    email: str
    subject: str
    employee_id: str
