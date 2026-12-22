from sqlalchemy import Column, Integer, String, ForeignKey
from app.db.base import Base

class Target(Base):
    __tablename__ = "targets"
    target_id = Column(Integer, primary_key = True, index = True)
    url = Column(String)
    interval = Column(Integer)
    owner_id = Column(Integer, ForeignKey("users.id"))
    target_type = Column(String(10), nullable=False, default="HTTP")