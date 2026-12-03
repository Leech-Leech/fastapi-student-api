from fastapi import APIRouter, HTTPException
from database import get_connection

router = APIRouter()

@router.delete("/teachers/{teacher_id}")
def delete_teacher(teacher_id: int):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM teachers WHERE id = %s", (teacher_id,))
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="Teacher not found")

        connection.commit()
        return {"message": "Teacher deleted successfully"}
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()