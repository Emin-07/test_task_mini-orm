from fastapi import APIRouter
from src.database.queries import get_session
from fastapi import Depends
from src.database.conn.db_models import Client

from src.schemes.client import ClientBase, ClientScheme, ClientUpdate
from sqlalchemy import select

router = APIRouter(prefix="/client", tags=["client"])


async def get_clients(offset: int = 0, limit: int = 5, session=Depends(get_session)):
    res = await session.scalars(
        select(Client).offset(offset).limit(limit).order_by(Client.id)
    )
    clients = res.all()

    validated_clients = [ClientScheme.model_validate(client) for client in clients]
    return validated_clients


async def create_client(client_data: ClientBase, session=Depends(get_session)):
    new_client = Client(**client_data.dict())
    session.add(new_client)
    await session.commit()
    await session.refresh(new_client)
    return ClientScheme.model_validate(new_client)
