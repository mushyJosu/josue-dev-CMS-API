import os
from pathlib import Path
from datetime import datetime, timedelta, timezone
from typing import Optional
from dotenv import load_dotenv
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from passlib.context import CryptContext

def _load_env():
    for parent in Path(__file__).resolve().parents:
        env_file = parent / ".env"
        if env_file.is_file():
            load_dotenv(env_file)
            return

_load_env()

SECRET_KEY = os.getenv("JWT_SECRET")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
INSECURE_SECRETS = {"change-this-secret", "dev-secret-change-me", "replace-with-a-long-random-secret"}
INSECURE_PASSWORDS = {"admin123", "replace-with-a-strong-password"}

if not SECRET_KEY or not ADMIN_PASSWORD:
    raise RuntimeError("Configura JWT_SECRET y ADMIN_PASSWORD en el .env de la raíz.")
if SECRET_KEY in INSECURE_SECRETS or ADMIN_PASSWORD in INSECURE_PASSWORDS:
    raise RuntimeError("JWT_SECRET y ADMIN_PASSWORD usan valores de ejemplo. Configura credenciales propias.")
if len(SECRET_KEY) < 32:
    raise RuntimeError("JWT_SECRET debe tener al menos 32 caracteres.")
if len(ADMIN_PASSWORD) < 8:
    raise RuntimeError("ADMIN_PASSWORD debe tener al menos 8 caracteres.")

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "480"))
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()

# hash of default/admin password computed at import for env-provided plain password
def verify_password(plain_password: str, username: str) -> bool:
    return username == ADMIN_USERNAME and plain_password == ADMIN_PASSWORD

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No autenticado",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    if username != ADMIN_USERNAME:
        raise credentials_exception
    return {"username": username}
