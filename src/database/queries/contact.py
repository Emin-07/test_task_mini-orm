from sqlalchemy import select
from sqlalchemy.orm import selectinload, joinedload
from . import get_session
from fastapi import Depends
from src.database.conn.db_models import Contact, Client, Channel, Operator
from src.schemes.relations import ContactRelScheme
from src.schemes.contact import ContactBase, ContactScheme, CreateContact, ContactUpdate
from src.schemes.client import ClientBase
from random import randint


async def get_contacts(offset: int = 0, limit: int = 5, session=Depends(get_session)):
    res = await session.scalars(
        select(Contact).offset(offset).limit(limit).order_by(Contact.id)
    )
    contacts = res.all()

    validated_contacts = [ContactScheme.model_validate(contact) for contact in contacts]
    return validated_contacts


async def create_contact(data: CreateContact, session=Depends(get_session)):
    client = await session.get(Client, data.client_id)
    if client is None:
        new_client = Client(**ClientBase(email="newlycreated@new.com").dict())
        session.add(new_client)
        await session.commit()
        await session.refresh(new_client)

    channel = await session.get(
        Channel,
        data.channel_id,
        options=[selectinload(Channel.operator_weights)],
    )

    # Logic
    all_weight = 0
    for comb in channel.operator_weights:
        all_weight += getattr(comb, "weight")

    chosen_weight = randint(0, all_weight + 1)

    diff_boxes = []
    for box in channel.operator_weights:
        diff_box = box
        diff_box.weight = abs(chosen_weight - diff_box.weight)
        diff_boxes.append(diff_box)
    result = diff_boxes[0]
    for box in diff_boxes:
        if box.weight < result.weight:
            result = box
    data = ContactBase(**data.model_dump())
    setattr(data, "assigned_operator_id", getattr(result, "operator_id"))

    new_contact = Contact(**data.dict())
    new_contact.operator = await session.get(Operator, new_contact.assigned_operator_id)
    session.add(new_contact)
    await session.commit()
    await session.refresh(new_contact)
    contact_with_rels = await session.get(
        Contact,
        new_contact.id,
        options=[
            selectinload(Contact.contact_client),
            selectinload(Contact.operator),
        ],
    )
    await session.refresh(new_contact, ["operator", "contact_client"])

    return ContactRelScheme.model_validate(contact_with_rels)


async def change_contact(
    contact_id: int, contact_data: ContactUpdate, session=Depends(get_session)
):
    new_contact_dict = contact_data.model_dump(exclude_unset=True)
    original_contact = await session.get(
        Contact,
        contact_id,
        options=[
            selectinload(Contact.contact_client),
            selectinload(Contact.operator),
        ],
    )
    for key, value in new_contact_dict.items():
        setattr(original_contact, key, value)

    await session.commit()
    await session.refresh(original_contact)

    return ContactRelScheme.model_validate(original_contact)
