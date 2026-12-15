from pydantic import BaseModel, EmailStr, field_validator

class UserCreate(BaseModel):
    email: EmailStr 
    password: str
    full_name: str

    @field_validator('password')
    @classmethod
    def password_checker(cls, value):
        if len(value)<8:
            raise ValueError("Password should contain 8 or more characters")
        
        return value

    
class UserLogin(BaseModel):
    email: EmailStr 
    password: str


class UserOut(BaseModel):
    id: int
    email: EmailStr 
    full_name: str
    
    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token : str 
    token_type : str = 'bearer'
