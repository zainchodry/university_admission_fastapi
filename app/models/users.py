from tortoise import fields, models
from enum import Enum


class Role(str, Enum):
    admin = "admin"
    staff = "staff"
    student = "student"
    professor = "professor"

class User(models.Model):
    id = fields.IntField(pk=True)
    email = fields.CharField(max_length=255, unique=True)
    full_name = fields.CharField(max_length=255, null=True)
    password = fields.CharField(max_length=255)
    role = fields.CharEnumField(Role, default=Role.student)
    is_active = fields.BooleanField(default=True)
    created_at = fields.DatetimeField(auto_now_add=True)

    applications: fields.ReverseRelation["models.AdmissionApplication"]
