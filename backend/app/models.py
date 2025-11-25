from pydantic import BaseModel, EmailStr

class UserRegistration(BaseModel):
    email: EmailStr
    username: str
    password: str
    full_name: str

class UserResponse(BaseModel):
    id: str
    email: str
    username: str
    message: str