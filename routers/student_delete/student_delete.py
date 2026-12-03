from fastapi import APIRouter, HTTPException
from database import get_connection

router = APIRouter()

@router.delete("/students/{student_id}")
def delete_student(student_id: int):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM students WHERE id = %s", (student_id,))
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="Student not found")

        connection.commit()
        return {"message": "Student deleted successfully"}
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()