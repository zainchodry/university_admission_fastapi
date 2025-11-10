from fastapi import Depends, HTTPException, status
from app.utils.jwt_handler import decode_token
from app.models.users import User

async def role_required(required_roles: list, token_data=Depends(decode_token)):
    user_role = token_data.get("role")
    if user_role not in required_roles:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Access denied for role '{user_role}'"
        )
    return token_data
