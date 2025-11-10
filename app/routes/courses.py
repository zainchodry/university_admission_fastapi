from fastapi import APIRouter, HTTPException, Depends, status
from typing import List
from app.models.university import Course
from app.models.users import User, Role
from app.schemas.courses import CourseCreate, CourseOut
from app.utils.jwt_handler import get_current_user

router = APIRouter()

async def check_admin(user: User):
    if user.role not in [Role.professor, Role.admin, Role.staff]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only professors, staff, and admins can add or modify courses"
        )

@router.post("/courses", response_model=CourseOut)
async def create_course(course: CourseCreate, current_user: User = Depends(get_current_user)):
    await check_admin(current_user)
    new_course = await Course.create(**course.dict())
    return new_course  # ✅ return directly

@router.get("/courses", response_model=List[CourseOut])
async def get_courses(current_user: User = Depends(get_current_user)):
    await check_admin(current_user)
    courses = await Course.all()
    return courses  # ✅ return directly

@router.get("/courses/{course_id}", response_model=CourseOut)
async def get_course_id(course_id: int, current_user: User = Depends(get_current_user)):
    await check_admin(current_user)
    course = await Course.get_or_none(id=course_id)
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
    return course  # ✅ return directly

@router.put("/courses/{course_id}", response_model=CourseOut)
async def update_course(course_id: int, course: CourseCreate, current_user: User = Depends(get_current_user)):
    await check_admin(current_user)
    existing = await Course.get_or_none(id=course_id)
    if not existing:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
    await existing.update_from_dict(course.dict(exclude_unset=True))
    await existing.save()
    return existing  # ✅ return directly

@router.delete("/courses/{course_id}")
async def delete_course(course_id: int, current_user: User = Depends(get_current_user)):
    await check_admin(current_user)
    course = await Course.get_or_none(id=course_id)
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
    await course.delete()
    return {"message": "Course deleted successfully"}
