from fastapi import APIRouter, HTTPException
from database import get_connection

router = APIRouter()

@router.get("/grades/{grade_id}")
def get_grade_by_id(grade_id: int):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id, student_id, subject, grade FROM grades WHERE id = %s",
                (grade_id,)
            )
            grade = cursor.fetchone()

        if grade is None:
            raise HTTPException(status_code=404, detail="Grade not found")

        return grade
    finally:
        connection.close()