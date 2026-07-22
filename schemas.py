from typing import Annotated
from pydantic import BaseModel, Field

class UserCreate(BaseModel):
    name: Annotated[str, Field(max_length=50)]
    address: Annotated[str, Field(max_length=255)]
    phone: Annotated[str, Field(max_length=13)]

class UserResponse(UserCreate):
    id: int

class MessageResponse(BaseModel):
    message: str





