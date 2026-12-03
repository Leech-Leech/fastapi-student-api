from pydantic import BaseModel, Field

class Student(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    age: int = Field(gt=0)