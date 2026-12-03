from fastapi import APIRouter
from database import get_connection
from model.student_model import Student

router = APIRouter()

@router.post("/students", status_code=201)
def add_student(student: Student):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO students (name, age) VALUES (%s, %s)",
                (student.name, student.age)
            )
            new_id = cursor.lastrowid

        connection.commit()
        return {
            "message": "Student added successfully",
            "student": {"id": new_id, "name": student.name, "age": student.age}
        }
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()