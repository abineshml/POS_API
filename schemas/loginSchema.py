from typing import Optional
from pydantic import BaseModel

class RegisterCreate(BaseModel):
    email: str
    password: str
    name: str
    roleID: int

class LoginCreate(BaseModel):
    email: str
    password: str