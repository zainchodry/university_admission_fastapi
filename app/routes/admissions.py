from fastapi import APIRouter, HTTPException, Depends, status
from typing import List
from app.models.university import AdmissionApplication
from app.models.users import User
from app.schemas.admissions import AdmissionCreate, AdmissionOut
from app.utils.jwt_handler import get_current_user
from app.routes.courses import check_admin
from tortoise.exceptions import IntegrityError

router = APIRouter()

@router.post("/admissions", response_model=AdmissionOut)
async def create_admission(
    admission: AdmissionCreate,
    current_user: User = Depends(get_current_user)
):
    try:
        admission_obj = await AdmissionApplication.create(
            **admission.dict(),
            applicant=current_user  # set the logged-in user
        )
    except IntegrityError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return admission_obj  # ✅ return directly

@router.get("/admissions", response_model=List[AdmissionOut])
async def get_admissions(current_user: User = Depends(get_current_user)):
    await check_admin(current_user)
    admissions = await AdmissionApplication.all()
    return admissions  # ✅ return directly

@router.get("/admissions/{admission_id}", response_model=AdmissionOut)
async def get_admission_id(admission_id: int, current_user: User = Depends(get_current_user)):
    await check_admin(current_user)
    admission = await AdmissionApplication.get_or_none(id=admission_id)
    if not admission:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Admission not found")
    return admission  # ✅ return directly

@router.put("/admissions/{admission_id}", response_model=AdmissionOut)
async def update_admission(
    admission_id: int,
    admission: AdmissionCreate,
    current_user: User = Depends(get_current_user)
):
    await check_admin(current_user)
    admission_obj = await AdmissionApplication.get_or_none(id=admission_id)
    if not admission_obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Admission not found")
    await admission_obj.update_from_dict(admission.dict(exclude_unset=True))
    await admission_obj.save()
    return admission_obj  # ✅ return directly

@router.delete("/admissions/{admission_id}")
async def delete_admission(admission_id: int, current_user: User = Depends(get_current_user)):
    await check_admin(current_user)
    admission_obj = await AdmissionApplication.get_or_none(id=admission_id)
    if not admission_obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Admission not found")
    await admission_obj.delete()
    return {"message": "Admission deleted successfully"}
