from pydantic import BaseModel, EmailStr
from typing import Optional
import enum
from datetime import datetime


class Role(str, enum.Enum):
    admin = "admin"
    student = "student"
    professor = "professor"
    staff = "staff"


class UserCreate(BaseModel):
    full_name:str
    email:EmailStr
    password:str
    role:Role = Role.student


class UserOut(BaseModel):
    full_name:str
    email:EmailStr
    role:Role
    is_active:bool
    created_at:datetime


class Token(BaseModel):
    access_token:str
    token_type:str = "bearer"
