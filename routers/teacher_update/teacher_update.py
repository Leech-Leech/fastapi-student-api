from fastapi import APIRouter, HTTPException
from database import get_connection
from model.teacher_model import Teacher

router = APIRouter()

@router.put("/teachers/{teacher_id}")
def update_teacher(teacher_id: int, updated_teacher: Teacher):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT id FROM teachers WHERE id = %s", (teacher_id,))
            if cursor.fetchone() is None:
                raise HTTPException(status_code=404, detail="Teacher not found")

            cursor.execute(
                "UPDATE teachers SET name = %s WHERE id = %s",
                (updated_teacher.name, teacher_id)
            )

        connection.commit()
        return {
            "message": "Teacher updated successfully",
            "teacher": {"id": teacher_id, "name": updated_teacher.name}
        }
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()