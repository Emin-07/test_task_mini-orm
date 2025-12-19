from fastapi import APIRouter, Depends
from src.schemes.relations import ContactRelScheme
from src.database.queries import get_session
from src.database.queries.contact import create_contact, get_contacts, change_contact
from src.schemes.contact import ContactScheme
from typing import List

router = APIRouter(prefix="/contact", tags=["contact"])


@router.post("/", response_model=ContactRelScheme)
def create_contact_handle(contact: ContactRelScheme = Depends(create_contact)):
    return contact


@router.get("/", response_model=List[ContactScheme])
def get_contacts_handle(contacts: List[ContactScheme] = Depends(get_contacts)):
    return contacts


@router.patch("/", response_model=ContactRelScheme)
def change_contacts_handle(contacts: ContactRelScheme = Depends(change_contact)):
    return contacts
