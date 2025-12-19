from fastapi import APIRouter, Depends
from src.schemes.operator import OperatorScheme
from src.schemes.relations import OperatorRelScheme
from src.database.queries.operator import (
    get_operator,
    get_operators,
    create_operator,
    change_operator,
)
from typing import List
from src.database.queries import get_session

router = APIRouter(prefix="/operator", tags=["operator"])


@router.get("/{operator_id}/", response_model=OperatorRelScheme)
async def get_operator_handle(operator_id: int, session=Depends(get_session)):
    operator = await get_operator(operator_id, session)
    return operator


@router.get("/", response_model=List[OperatorScheme])
def get_operators_handle(operator: List[OperatorScheme] = Depends(get_operators)):
    return operator


@router.post("/", response_model=OperatorScheme)
def create_operator_handle(operator: OperatorScheme = Depends(create_operator)):
    return operator


@router.patch("/", response_model=OperatorScheme)
def change_operator_handle(operator: OperatorScheme = Depends(change_operator)):
    return operator
