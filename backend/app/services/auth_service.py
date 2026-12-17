from app.models.user import User
from app.db.base import Base, SessionLocal as db
from app.schemas.user import UserCreate
from app.core.security import hash_password, verify_password

def get_user_by_email(db,email):

    return db.query(User).filter(User.email == email).first()

def create_user(db: db, payload: UserCreate):
    hashed_password = hash_password(payload.password)
    obj = User(
        email=payload.email,
        password_hash=hashed_password,
        full_name=payload.full_name
    )

    try:    
        db.add(obj)
        db.commit()
        db.refresh(obj)
        return obj
    except Exception:
        db.rollback()
        raise

def authenticate_user(db: db, email: str, password: str):
    user = get_user_by_email(db, email)

    if not user:
        return None

    if not verify_password(password, user.password_hash):
        return None

    return user



