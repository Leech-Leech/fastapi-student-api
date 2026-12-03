from fastapi import APIRouter
from database import get_connection

router = APIRouter()

@router.get("/students")
def get_students():
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT id, name, age FROM students ORDER BY id")
            students = cursor.fetchall()

        return {"students": students}
    finally:
        connection.close()