from fastapi import APIRouter, HTTPException
from database import get_connection

router = APIRouter()

@router.get("/students/{student_id}")
def get_student_by_id(student_id: int):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id, name, age FROM students WHERE id = %s",
                (student_id,)
            )
            student = cursor.fetchone()

        if student is None:
            raise HTTPException(status_code=404, detail="Student not found")

        return student
    finally:
        connection.close()