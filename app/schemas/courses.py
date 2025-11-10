from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CourseBase(BaseModel):
    code: str
    title: str
    description: Optional[str] = None

class CourseCreate(CourseBase):
    professor: Optional[int] = None

class CourseOut(CourseBase):
    id: int
    professor: Optional[int]
    class Config:
        orm_mode = True
