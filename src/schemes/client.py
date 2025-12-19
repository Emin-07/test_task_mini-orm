from pydantic import BaseModel, Field, EmailStr, ConfigDict
from typing import Optional


class ClientBase(BaseModel):
    email: EmailStr = Field(
        default="example@example.com",
        description="email of the client",
        examples=["example@example.com"],
    )
    model_config = ConfigDict(from_attributes=True)


class ClientUpdate(BaseModel):
    email: Optional[EmailStr] = None


class ClientScheme(ClientBase):
    id: int = Field(description="Unique identifier")


# Rels,contact should've contacts it's ever made, which contacts are active, and which are not
