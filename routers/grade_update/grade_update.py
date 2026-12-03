from fastapi import APIRouter, HTTPException
from database import get_connection
from model.grade_model import Grade

router = APIRouter()

@router.put("/grades/{grade_id}")
def update_grade(grade_id: int, updated_grade: Grade):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT id FROM grades WHERE id = %s", (grade_id,))
            if cursor.fetchone() is None:
                raise HTTPException(status_code=404, detail="Grade not found")

            cursor.execute("SELECT id FROM students WHERE id = %s", (updated_grade.student_id,))
            if cursor.fetchone() is None:
                raise HTTPException(status_code=404, detail="Student not found")

            cursor.execute(
                "UPDATE grades SET student_id = %s, subject = %s, grade = %s WHERE id = %s",
                (updated_grade.student_id, updated_grade.subject,
                 updated_grade.grade, grade_id)
            )

        connection.commit()
        return {
            "message": "Grade updated successfully",
            "grade": {"id": grade_id, "student_id": updated_grade.student_id,
                      "subject": updated_grade.subject, "grade": updated_grade.grade}
        }
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()