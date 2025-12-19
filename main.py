from fastapi import FastAPI
from src.routers import all_routers
from src.database.conn.data_helper import (
    recreate_tables,
    get_data_from_json,
    add_data_into_db,
)
import uvicorn


app = FastAPI()

app.include_router(all_routers)


@app.get("/", response_model=dict)
async def get_root() -> dict:
    return {"message": "Hello world!"}


@app.put("/create_tables")
async def create_tables() -> dict:
    await recreate_tables()
    return {"message": "Done"}


@app.get("/data")
async def get_data() -> dict:
    data = await get_data_from_json()
    return data


@app.post("/add-data")
async def add_data() -> dict:
    data = await get_data_from_json()
    await add_data_into_db(data)
    return {"message": "Done"}


if __name__ == "__main__":
    uvicorn.run(app="main:app", reload=True)
