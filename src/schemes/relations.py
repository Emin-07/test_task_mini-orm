from src.schemes.channel import ChannelScheme
from src.schemes.operator import OperatorScheme
from src.schemes.contact import ContactScheme
from src.schemes.client import ClientScheme
from src.schemes.operator_channel_weights import OperatorChannelWeightScheme

from typing import List
from typing import Optional


class OperatorRelScheme(OperatorScheme):
    channel_weights: List["OperatorChannelWeightScheme"] = []
    contacts: List["ContactScheme"] = []


class ChannelRelScheme(ChannelScheme):
    operator_weights: List["OperatorChannelWeightScheme"] = []


class OperatorChannelWeightRelScheme(OperatorChannelWeightScheme):
    operator: "OperatorScheme"
    channel: "ChannelScheme"


class ClientRelScheme(ClientScheme):
    client_contacts: List["ContactScheme"]


class ContactRelScheme(ContactScheme):
    contact_client: Optional["ClientScheme"] = None
    operator: Optional["OperatorScheme"] = None

    @classmethod
    def model_validate(cls, obj, **kwargs):
        # Ensure we work with a dictionary, not SQLAlchemy object directly
        if hasattr(obj, "__table__"):  # It's a SQLAlchemy model
            # Convert to dict with explicit relationship handling
            data = {
                **{c.name: getattr(obj, c.name) for c in obj.__table__.columns},
                "contact_client": None,
                "operator": None,
            }

            # Safely get relationships
            try:
                if obj.contact_client:
                    data["contact_client"] = {
                        c.name: getattr(obj.contact_client, c.name)
                        for c in obj.contact_client.__table__.columns
                    }
            except:
                pass

            try:
                if obj.operator:
                    data["operator"] = {
                        c.name: getattr(obj.operator, c.name)
                        for c in obj.operator.__table__.columns
                    }
            except:
                pass

            return super().model_validate(data, **kwargs)

        return super().model_validate(obj, **kwargs)
