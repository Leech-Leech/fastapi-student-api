from fastapi import APIRouter
from database import get_connection

router = APIRouter()

@router.get("/teachers")
def get_teachers():
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT id, name FROM teachers ORDER BY id")
            teachers = cursor.fetchall()

        return {"teachers": teachers}
    finally:
        connection.close()