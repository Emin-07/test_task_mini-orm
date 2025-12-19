from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class OperatorBase(BaseModel):
    name: str = Field(description="Name of the operator")
    is_active: bool = Field(
        default=True,
        description="Status of operator, it can be active(True) or inactive(False)",
    )
    max_load: int = Field(
        default=1, description="Amount of contacts the operator can work with"
    )
    model_config = ConfigDict(from_attributes=True)


class OperatorScheme(OperatorBase):
    id: int = Field(description="Unique identifier")


class OperatorUpdate(BaseModel):
    name: Optional[str] = None
    is_active: Optional[bool] = None
    max_load: Optional[int] = None


# Operator should have rels, with which contacts he is workingm only when they are assigned,
