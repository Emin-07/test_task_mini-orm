from src.database.conn.db_setup import session_factory


async def get_session():
    async with session_factory() as session:
        yield session
