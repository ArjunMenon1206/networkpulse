from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.base import get_db
from app.services.auth_service import get_user_by_email, create_user, authenticate_user
from app.schemas.user import UserCreate, UserLogin, UserOut, Token
from app.core.security import create_access_token



router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

# Register
@router.post("/register",
              response_model = UserOut, 
              status_code = status.HTTP_201_CREATED)

def register(
    payload :UserCreate, 
    db : Session = Depends(get_db)
):
    existing_user = get_user_by_email(db, payload.email)

    if existing_user:
        raise HTTPException(
            status_code = status.HTTP_409_CONFLICT,
            detail = "Email already registered"
        )

    user = create_user(db, payload)

    return user

# login

@router.post(
    "/login",
    response_model = Token 
)

def login(
    payload: UserLogin,
    db : Session = Depends(get_db)
):
    user = authenticate_user(
        db,
        payload.email,
        payload.password
    )

    if not user:
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    access_token = create_access_token(
        data={"sub": str(user.id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

    