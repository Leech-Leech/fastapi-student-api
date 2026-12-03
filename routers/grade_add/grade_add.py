from fastapi import APIRouter, HTTPException
from database import get_connection
from model.grade_model import Grade

router = APIRouter()

@router.post("/grades", status_code=201)
def add_grade(new_grade: Grade):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT id FROM students WHERE id = %s", (new_grade.student_id,))
            if cursor.fetchone() is None:
                raise HTTPException(status_code=404, detail="Student not found")

            cursor.execute(
                "INSERT INTO grades (student_id, subject, grade) VALUES (%s, %s, %s)",
                (new_grade.student_id, new_grade.subject, new_grade.grade)
            )
            new_id = cursor.lastrowid

        connection.commit()
        return {
            "message": "Grade added successfully",
            "grade": {"id": new_id, "student_id": new_grade.student_id,
                      "subject": new_grade.subject, "grade": new_grade.grade}
        }
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()