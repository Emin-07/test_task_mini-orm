from fastapi import APIRouter
from src.routers import channel, client, contact, operator

all_routers = APIRouter(prefix="/api")

all_routers.include_router(channel.router)
all_routers.include_router(client.router)
all_routers.include_router(contact.router)
all_routers.include_router(operator.router)
