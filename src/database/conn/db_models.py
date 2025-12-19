from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey
from .db_setup import Base
from typing import Annotated, List, Optional
import datetime

intpk = Annotated[int, mapped_column(primary_key=True)]
DateStr = Annotated[
    str,
    mapped_column(
        server_default=datetime.datetime.strftime(
            datetime.datetime.utcnow(), "%Y-%m-%d"
        )
    ),
]


class Operator(Base):
    __tablename__ = "operators"
    id: Mapped[intpk]

    name: Mapped[str]
    is_active: Mapped[bool]
    max_load: Mapped[int]

    channel_weights: Mapped[List["OperatorChannelWeight"]] = relationship(
        back_populates="operator", cascade="all, delete-orphan"
    )

    contacts: Mapped[List["Contact"]] = relationship(
        back_populates="operator", cascade="delete, all"
    )


class Channel(Base):
    __tablename__ = "channels"

    id: Mapped[intpk]
    name: Mapped[str]

    operator_weights: Mapped[List["OperatorChannelWeight"]] = relationship(
        back_populates="channel",
        cascade="all, delete-orphan",
    )


class OperatorChannelWeight(Base):
    __tablename__ = "operator_channel_weights"
    id: Mapped[intpk]
    operator_id: Mapped[int] = mapped_column(
        ForeignKey("operators.id", ondelete="CASCADE")
    )
    channel_id: Mapped[int] = mapped_column(
        ForeignKey("channels.id", ondelete="CASCADE")
    )

    weight: Mapped[int] = mapped_column(default=0)

    operator: Mapped["Operator"] = relationship(back_populates="channel_weights")
    channel: Mapped["Channel"] = relationship(back_populates="operator_weights")


class Client(Base):
    __tablename__ = "clients"

    id: Mapped[intpk]

    email: Mapped[str]

    client_contacts: Mapped[List["Contact"]] = relationship(
        back_populates="contact_client", cascade="all, delete", passive_deletes=True
    )


class Contact(Base):
    __tablename__ = "contacts"
    id: Mapped[intpk]

    timestamp: Mapped[DateStr]

    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id", ondelete="CASCADE"))
    channel_id: Mapped[int] = mapped_column(
        ForeignKey("channels.id", ondelete="CASCADE")
    )
    assigned_operator_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("operators.id", ondelete="CASCADE")
    )
    status: Mapped[str]
    content: Mapped[str]

    contact_client: Mapped["Client"] = relationship(back_populates="client_contacts")
    operator: Mapped["Operator"] = relationship(back_populates="contacts")
