from sqlalchemy import Column, Integer, String, DateTime, func
from app.db.base import Base
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key = True, index = True)
    email = Column(String(255), unique = True, nullable = False, index = True)
    password_hash = Column(String(255), nullable = False)
    full_name = Column(String(100))
    created_at = Column(DateTime, server_default = func.now())