from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from auth import verify_password, create_access_token, ADMIN_USERNAME

router = APIRouter(tags=["Auth"])

class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

@router.post("/auth/login", response_model=TokenResponse)
def login(data: LoginRequest):
    if not verify_password(data.password, data.username):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciales inválidas")
    token = create_access_token({"sub": ADMIN_USERNAME})
    return {"access_token": token, "token_type": "bearer"}
