from src.database.conn.db_models import (
    Base,
    Channel,
    Contact,
    Operator,
    Client,
    OperatorChannelWeight,
)
from src.database.conn.db_setup import engine, session_factory
import aiofiles
import json
from typing import Dict, List


async def recreate_tables() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)


async def get_data_from_json():
    async with aiofiles.open("test_data.json") as f:
        content = await f.read()
        data = json.loads(content)
        return data


async def add_data_into_db(data: Dict[str, List]):
    async with session_factory() as session:
        if "operators" in data:
            session.add_all([Operator(**operator) for operator in data["operators"]])
            await session.flush()

        if "channels" in data:
            session.add_all([Channel(**channel) for channel in data["channels"]])
            await session.flush()

        if "operator_channel_weights" in data:
            session.add_all(
                [
                    OperatorChannelWeight(**operator_weight)
                    for operator_weight in data["operator_channel_weights"]
                ]
            )
            await session.flush()
        if "clients" in data:
            session.add_all([Client(**client) for client in data["clients"]])
            await session.flush()

        if "contacts" in data:
            session.add_all([Contact(**contact) for contact in data["contacts"]])
            await session.flush()

        await session.commit()
