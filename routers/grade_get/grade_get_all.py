from fastapi import APIRouter
from database import get_connection

router = APIRouter()

@router.get("/grades")
def get_grades():
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT id, student_id, subject, grade FROM grades ORDER BY id")
            grades = cursor.fetchall()

        return {"grades": grades}
    finally:
        connection.close()