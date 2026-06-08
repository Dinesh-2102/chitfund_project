from pydantic import BaseModel

class LoginRequest(BaseModel):
    username: str
    password: str

class CustomerLoginRequest(BaseModel):
    username: str
    password: str