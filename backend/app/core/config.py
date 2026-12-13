import os
from dotenv import load_dotenv

load_dotenv()

database_url = os.getenv("DATABASE_URL")
secret_key = os.getenv("SECRET_KEY")
algorithm = os.getenv("ALGORITHM", default="HS256")

access_token_expire_minutes = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

if not database_url:
    raise ValueError("Database URL is missing from environment variables!")
if not secret_key:
    raise ValueError("Secret Key is missing from environment variables!")

class Settings:
    DATABASE_URL = database_url
    SECRET_KEY = secret_key
    ALGORITHM = algorithm
    ACCESS_TOKEN_EXPIRE_MINUTES = access_token_expire_minutes

settings = Settings()
