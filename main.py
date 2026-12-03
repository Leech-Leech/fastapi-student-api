from fastapi import FastAPI

from routers.student_add.student_add import router as add_student
from routers.student_get.student_get_all import router as get_all_students
from routers.student_get.student_get_all_by_id import router as get_student_by_id
from routers.student_update.student_update import router as update_student
from routers.student_delete.student_delete import router as delete_student

from routers.teacher_add.teacher_add import router as add_teacher
from routers.teacher_get.teacher_get_all import router as get_all_teachers
from routers.teacher_get.teacher_get_all_by_id import router as get_teacher_by_id
from routers.teacher_update.teacher_update import router as update_teacher
from routers.teacher_delete.teacher_delete import router as delete_teacher

from routers.grade_add.grade_add import router as add_grade
from routers.grade_get.grade_get_all import router as get_all_grades
from routers.grade_get.grade_get_all_by_id import router as get_grade_by_id
from routers.grade_update.grade_update import router as update_grade
from routers.grade_delete.grade_delete import router as delete_grade

app = FastAPI(title="Student CRUD API")

app.include_router(add_student)
app.include_router(get_all_students)
app.include_router(get_student_by_id)
app.include_router(update_student)
app.include_router(delete_student)

app.include_router(add_teacher)
app.include_router(get_all_teachers)
app.include_router(get_teacher_by_id)
app.include_router(update_teacher)
app.include_router(delete_teacher)

app.include_router(add_grade)
app.include_router(get_all_grades)
app.include_router(get_grade_by_id)
app.include_router(update_grade)
app.include_router(delete_grade)

@app.get("/")
def home():
    return {"message": "FastAPI is running!"}