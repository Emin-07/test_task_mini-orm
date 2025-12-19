from fastapi import APIRouter, Depends
from src.database.queries.client import create_client, get_clients
from src.schemes.client import ClientScheme
from typing import List

router = APIRouter(prefix="/client", tags=["client"])


@router.get("/", response_model=List[ClientScheme])
def get_clients_handle(clients: List[ClientScheme] = Depends(get_clients)):
    return clients


@router.post("/", response_model=ClientScheme)
def create_client_handle(clients: ClientScheme = Depends(create_client)):
    return clients
