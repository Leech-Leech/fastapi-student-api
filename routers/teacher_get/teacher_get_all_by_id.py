from fastapi import APIRouter, HTTPException
from database import get_connection

router = APIRouter()

@router.get("/teachers/{teacher_id}")
def get_teacher_by_id(teacher_id: int):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id, name FROM teachers WHERE id = %s",
                (teacher_id,)
            )
            teacher = cursor.fetchone()

        if teacher is None:
            raise HTTPException(status_code=404, detail="Teacher not found")

        return teacher
    finally:
        connection.close()