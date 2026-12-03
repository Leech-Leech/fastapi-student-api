from pydantic import BaseModel, Field

class Grade(BaseModel):
    student_id: int = Field(gt=0)
    subject: str = Field(min_length=1, max_length=100)
    grade: int = Field(ge=0, le=100)