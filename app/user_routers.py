from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from datetime import datetime, timedelta
from typing import List
from . import schemas, database, auth
#    Router for user management endpoints, der inkluderer login, registrering, password ændring, deaktivering og reaktivering, alle beskyttet med JWT authentication.
router = APIRouter(prefix="/api/v1", tags=["auth/users"])
#    Endpoints for login, registrering, password ændring, deaktivering og reaktivering, alle beskyttet med JWT authentication.
@router.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = database.get_user_by_username(form_data.username)
    if not user or not auth.verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not user["is_active"]:
        raise HTTPException(status_code=400, detail="Inactive user")
#    Opretter en JWT token med brugerdata og udløbstid.    
    access_token_expires = timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = auth.create_access_token(
        data={"sub": user["username"], "is_admin": user["is_admin"]},
        expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}
#    Endpoints for login, registrering, password ændring, deaktivering og reaktivering, alle beskyttet med JWT authentication.
@router.post("/register", response_model=schemas.User, status_code=status.HTTP_201_CREATED)
def register(user_in: schemas.UserCreate):
    if database.get_user_by_username(user_in.username):
        raise HTTPException(status_code=400, detail="Username already registered")
    
    users = database.load_users()
    new_user = {
        "id": database.get_next_user_id(users),
        "username": user_in.username,
        "hashed_password": auth.get_password_hash(user_in.password),
        "is_admin": False,
        "is_active": True,
        "created_at": datetime.now().isoformat()
    }
    users.append(new_user)
    database.save_users(users)
    return new_user
#    Endpoints for login, registrering, password ændring, deaktivering og reaktivering, alle beskyttet med JWT authentication.
@router.put("/users/change-password", status_code=status.HTTP_200_OK)
def change_password(passwords: schemas.UserCreate, current_user: dict = Depends(auth.get_current_user)):
    users = database.load_users()
    for user in users:
        if user["username"] == current_user["username"]:
            user["hashed_password"] = auth.get_password_hash(passwords.password)
            database.save_users(users)
            return {"message": "Password updated successfully"}
    raise HTTPException(status_code=404, detail="User not found")
#    Endpoints for login, registrering, password ændring, deaktivering og reaktivering, alle beskyttet med JWT authentication.
@router.put("/users/deactivate", status_code=status.HTTP_200_OK)
def deactivate_self(current_user: dict = Depends(auth.get_current_user)):
    users = database.load_users()
    for user in users:
        if user["username"] == current_user["username"]:
            user["is_active"] = False
            database.save_users(users)
            return {"message": "Account deactivated"}
    raise HTTPException(status_code=404, detail="User not found")
#    Endpoints for login, registrering, password ændring, deaktivering og reaktivering, alle beskyttet med JWT authentication.
@router.put("/admin/reactivate/{username}", status_code=status.HTTP_200_OK)
def reactivate_user(username: str, current_user: dict = Depends(auth.get_current_user)):
    if not current_user.get("is_admin"):
        raise HTTPException(status_code=403, detail="Only admins can reactivate users")
    #    Henter alle brugere fra "database", finder den bruger der matcher det angivne username, sætter is_active til True og gemmer ændringerne. Hvis brugeren ikke findes, returneres en 404 fejl.
    users = database.load_users()
    for user in users:
        if user["username"] == username:
            user["is_active"] = True
            database.save_users(users)
            return {"message": f"User {username} reactivated"}
    raise HTTPException(status_code=404, detail="User not found")
