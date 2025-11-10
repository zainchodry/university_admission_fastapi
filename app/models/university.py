from tortoise import fields, models
from enum import Enum
from .users import User

class Course(models.Model):
    id = fields.IntField(pk=True)
    code = fields.CharField(max_length=20, unique=True)
    title = fields.CharField(max_length=255)
    description = fields.TextField(null=True)
    professor: fields.ForeignKeyNullableRelation[User] = fields.ForeignKeyField(
        'models.User', related_name='courses', null=True
    )

class AdmissionApplication(models.Model):
    id = fields.IntField(pk=True)
    applicant: fields.ForeignKeyRelation[User] = fields.ForeignKeyField(
        'models.User', related_name='applications'
    )
    course: fields.ForeignKeyRelation[Course] = fields.ForeignKeyField(
        'models.Course', related_name='applications'
    )
    statement = fields.TextField(null=True)
    status = fields.CharField(max_length=20, default='pending')
    created_at = fields.DatetimeField(auto_now_add=True)
    reviewed_by: fields.ForeignKeyNullableRelation[User] = fields.ForeignKeyField(
        'models.User', related_name='reviews', null=True
    )
