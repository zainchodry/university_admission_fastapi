from fastapi import APIRouter, HTTPException, status
from app.models.users import User
from app.schemas.users import UserCreate, UserOut, Token
from app.utils.jwt_handler import access_token

router = APIRouter()


@router.post("/login", response_model=Token)
async def login(user: UserCreate):
    """
    Login endpoint using Tortoise ORM.
    """
    # Fetch user by email
    db_user = await User.get_or_none(email=user.email)

    if not db_user or db_user.password != user.password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid Email or Password"
        )

    # Create JWT token
    token = access_token({"sub": db_user.email})
    return {"access_token": token, "token_type": "bearer"}


@router.post("/register", response_model=UserOut)
async def register(user: UserCreate):
    """
    Register endpoint using Tortoise ORM.
    """
    # Check if user already exists
    existing_user = await User.get_or_none(email=user.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email Already Exists"
        )

    # Create new user
    new_user = await User.create(**user.dict())
    return new_user
