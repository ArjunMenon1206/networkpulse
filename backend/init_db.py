from app.models import user
from app.db.base import Base,engine

Base.metadata.create_all(bind=engine)
print("tables:", list(Base.metadata.tables.keys()))

