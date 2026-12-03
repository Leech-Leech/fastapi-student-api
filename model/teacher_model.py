from pydantic import BaseModel, Field

class Teacher(BaseModel):
    name: str = Field(min_length=1, max_length=100)