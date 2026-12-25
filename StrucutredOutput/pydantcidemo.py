from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name: str
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(None, ge=0.0, le=10.0)

new_student = {"name": "John Doe", "age": 20, "email": "john.doe@example.com", "cgpa": 8.5}
student_instance = Student(**new_student)
print(dict(student_instance)['cgpa'])