from pydantic import Field, BaseModel, ConfigDict
from typing import Optional


class OperatorChannelWeightBase(BaseModel):
    operator_id: int = Field(description="Id of the operator")
    channel_id: int = Field(description="Id of the channel")

    weight: int = Field(description="Weight of operator in that specific channel")

    model_config = ConfigDict(from_attributes=True)


class OperatorChannelWeightScheme(OperatorChannelWeightBase):
    id: int = Field(description="Id of the operator_channel_weight")


class OperatorChannelWeightUpdate(BaseModel):
    operator_id: Optional[int] = None
    channel_id: Optional[int] = None

    weight: Optional[int] = None
