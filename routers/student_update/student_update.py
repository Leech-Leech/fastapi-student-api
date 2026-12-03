from fastapi import APIRouter, HTTPException
from database import get_connection
from model.student_model import Student

router = APIRouter()

@router.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT id FROM students WHERE id = %s", (student_id,))
            if cursor.fetchone() is None:
                raise HTTPException(status_code=404, detail="Student not found")

            cursor.execute(
                "UPDATE students SET name = %s, age = %s WHERE id = %s",
                (updated_student.name, updated_student.age, student_id)
            )

        connection.commit()
        return {
            "message": "Student updated successfully",
            "student": {"id": student_id, "name": updated_student.name,
                        "age": updated_student.age}
        }
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()