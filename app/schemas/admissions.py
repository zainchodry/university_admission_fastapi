from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class AdmissionBase(BaseModel):
    course_id: int
    statement: Optional[str] = None

class AdmissionCreate(AdmissionBase):
    pass

class AdmissionOut(AdmissionBase):
    id: int
    status: str
    created_at: datetime
    applicant_id: int
    reviewed_by_id: Optional[int] = None
    class Config:
        orm_mode = True
