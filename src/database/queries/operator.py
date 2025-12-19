from sqlalchemy import select
from sqlalchemy.orm import selectinload, joinedload
from . import get_session
from fastapi import Depends
from src.database.conn.db_models import Operator
from src.schemes.relations import OperatorRelScheme
from src.schemes.operator import OperatorBase, OperatorScheme, OperatorUpdate


async def get_operator(operator_id: int, session=Depends(get_session)):
    operator = await session.get(
        Operator,
        operator_id,
        options=[
            joinedload(Operator.channel_weights),
            joinedload(Operator.contacts),
        ],
    )

    validated_operator = OperatorRelScheme.model_validate(operator)
    return validated_operator


async def get_operators(offset: int = 0, limit: int = 5, session=Depends(get_session)):
    res = await session.scalars(
        select(Operator).offset(offset).limit(limit).order_by(Operator.id)
    )
    operators = res.all()

    validated_operators = [
        OperatorScheme.model_validate(operator) for operator in operators
    ]
    return validated_operators


async def create_operator(operator_data: OperatorBase, session=Depends(get_session)):
    new_operator = Operator(**operator_data.dict())
    session.add(new_operator)
    await session.commit()
    await session.refresh(new_operator)
    return OperatorScheme.model_validate(new_operator)


async def change_operator(
    operator_id: int, operator_data: OperatorUpdate, session=Depends(get_session)
):
    new_operator_dict = operator_data.model_dump(exclude_unset=True)
    original_operator = await session.get(Operator, operator_id)
    for key, value in new_operator_dict.items():
        setattr(original_operator, key, value)

    await session.commit()
    await session.refresh(original_operator)

    return OperatorScheme.model_validate(original_operator)
