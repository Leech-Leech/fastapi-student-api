from fastapi import APIRouter, HTTPException
from database import get_connection

router = APIRouter()

@router.delete("/grades/{grade_id}")
def delete_grade(grade_id: int):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM grades WHERE id = %s", (grade_id,))
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="Grade not found")

        connection.commit()
        return {"message": "Grade deleted successfully"}
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()