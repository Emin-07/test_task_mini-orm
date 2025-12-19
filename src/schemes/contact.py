from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from . import DateString
import datetime


class CreateContact(BaseModel):
    timestamp: DateString = Field(
        default=str(datetime.datetime.now(datetime.UTC).date()),
        description="Timestamp of when contact was made",
    )

    client_id: int = Field(description="Id of the client which made the contact")
    channel_id: int = Field(description="Id of the channel to which contact was made")

    status: str = Field(
        default="pending",
        examples=["pending", "assigned", "closed"],
        description="Status of the contact",
    )
    content: str = Field(description="Content of the contact")

    model_config = ConfigDict(from_attributes=True)


class ContactBase(CreateContact):
    assigned_operator_id: Optional[int] = Field(
        default=None,
        description="Id of the operator which is assigned to this contact,if not set  will be set automatically based on channel",
    )


class ContactUpdate(BaseModel):
    timestamp: Optional[DateString] = None

    client_id: Optional[int] = None
    channel_id: Optional[int] = None

    status: Optional[str] = None
    content: Optional[str] = None
    assigned_operator_id: Optional[int] = None


class ContactScheme(ContactBase):
    id: int = Field(description="Unique identifier")


# Should have rels on the client, channel, operator
