from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class ChannelBase(BaseModel):
    name: str = Field(description="name of the field")
    model_config = ConfigDict(from_attributes=True)


class ChannelScheme(ChannelBase):
    id: int = Field(description="Unique identifier")


class ChannelUpdate(BaseModel):
    name: Optional[str] = None
