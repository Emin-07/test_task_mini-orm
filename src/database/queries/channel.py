from sqlalchemy import select
from sqlalchemy.orm import selectinload, joinedload
from . import get_session
from fastapi import Depends
from src.database.conn.db_models import Channel, OperatorChannelWeight
from src.schemes.relations import ChannelRelScheme, OperatorChannelWeightRelScheme
from src.schemes.channel import ChannelBase, ChannelScheme, ChannelUpdate
from src.schemes.operator_channel_weights import (
    OperatorChannelWeightBase,
    OperatorChannelWeightScheme,
    OperatorChannelWeightUpdate,
)


async def get_channel(channel_id: int, session=Depends(get_session)):
    channel = await session.get(
        Channel,
        channel_id,
        options=[joinedload(Channel.operator_weights)],
    )

    validated_channel = ChannelRelScheme.model_validate(channel)
    return validated_channel


async def get_channels(offset: int = 0, limit: int = 5, session=Depends(get_session)):
    res = await session.scalars(
        select(Channel).offset(offset).limit(limit).order_by(Channel.id)
    )
    channels = res.all()

    validated_channels = [ChannelScheme.model_validate(channel) for channel in channels]
    return validated_channels


async def create_channel(channel_data: ChannelBase, session=Depends(get_session)):
    new_channel = Channel(**channel_data.dict())
    session.add(new_channel)
    await session.commit()
    await session.refresh(new_channel)
    return ChannelScheme.model_validate(new_channel)


async def change_channel(
    channel_id: int, channel_data: ChannelUpdate, session=Depends(get_session)
):
    new_channel_dict = channel_data.model_dump(exclude_unset=True)
    original_channel = await session.get(Channel, channel_id)
    for key, value in new_channel_dict.items():
        setattr(original_channel, key, value)

    await session.commit()
    await session.refresh(original_channel)

    return ChannelScheme.model_validate(original_channel)


"""





"""


async def get_operator_channel_weight(
    operator_channel_weight_id: int, session=Depends(get_session)
):
    operator_channel_weight = await session.get(
        OperatorChannelWeight,
        operator_channel_weight_id,
        options=[
            selectinload(OperatorChannelWeight.operator),
            selectinload(OperatorChannelWeight.channel),
        ],
    )

    validated_operator_channel_weight = OperatorChannelWeightRelScheme.model_validate(
        operator_channel_weight
    )
    return validated_operator_channel_weight


async def get_operator_channel_weights(
    offset: int = 0, limit: int = 5, session=Depends(get_session)
):
    res = await session.scalars(
        select(OperatorChannelWeight)
        .offset(offset)
        .limit(limit)
        .order_by(OperatorChannelWeight.id)
    )
    operator_channel_weights = res.all()

    validated_operator_channel_weights = [
        OperatorChannelWeightScheme.model_validate(operator_channel_weight)
        for operator_channel_weight in operator_channel_weights
    ]
    return validated_operator_channel_weights


async def create_operator_channel_weight(
    operator_channel_weight_data: OperatorChannelWeightBase,
    session=Depends(get_session),
):
    new_operator_channel_weight = OperatorChannelWeight(
        **operator_channel_weight_data.dict()
    )
    session.add(new_operator_channel_weight)
    await session.commit()
    await session.refresh(new_operator_channel_weight)
    return OperatorChannelWeightScheme.model_validate(new_operator_channel_weight)


async def change_operator_channel_weight(
    operator_channel_weight_id: int,
    operator_channel_weight_data: OperatorChannelWeightUpdate,
    session=Depends(get_session),
):
    new_operator_channel_weight_dict = operator_channel_weight_data.model_dump(
        exclude_unset=True
    )
    original_operator_channel_weight = await session.get(
        OperatorChannelWeight, operator_channel_weight_id
    )
    for key, value in new_operator_channel_weight_dict.items():
        setattr(original_operator_channel_weight, key, value)

    await session.commit()
    await session.refresh(original_operator_channel_weight)

    return OperatorChannelWeightScheme.model_validate(original_operator_channel_weight)
