from fastapi import APIRouter
from database import get_connection
from model.teacher_model import Teacher

router = APIRouter()

@router.post("/teachers", status_code=201)
def add_teacher(teacher: Teacher):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO teachers (name) VALUES (%s)",
                (teacher.name,)
            )
            new_id = cursor.lastrowid

        connection.commit()
        return {
            "message": "Teacher added successfully",
            "teacher": {"id": new_id, "name": teacher.name}
        }
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()