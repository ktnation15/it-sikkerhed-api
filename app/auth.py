import os
from datetime import datetime, timedelta
from typing import Optional
from passlib.context import CryptContext
from jose import JWTError, jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from . import database

# JWT Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-here-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/login")
#    Hasher et klart tekst-password til en sikker hash.
def hash_password(password: str):
    return pwd_context.hash(password)
#    Verificerer et klart tekst-password mod en hash.
def get_password_hash(password: str):
    return pwd_context.hash(password)
#    Verificerer et klart tekst-password mod en hash.
def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)
#    Opretter en JWT token med brugerdata og udløbstid.
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
#    Afhængighed der validerer JWT token og returnerer den aktuelle bruger.
def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        is_admin: bool = payload.get("is_admin", False)
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    # Hent brugerdata fra "database" baseret på username i token
    user = database.get_user_by_username(username)
    if user is None:
        raise credentials_exception
    return user
#    Initialiserer admin-brugeren ved opstart, hvis ingen brugere findes.
def initialize_admin():
    users = database.load_users()
    if not users:  # Tom liste → opret admin
        admin_user = {
            "id": 1,
            "username": "admin",
            "hashed_password": hash_password("admin123"),
            "is_admin": True,
            "is_active": True,
            "created_at": datetime.utcnow().isoformat()
        }
        database.save_users([admin_user])
        print("Admin user created: username=admin / password=admin123")
