from fastapi import APIRouter, Depends
from src.schemes.channel import ChannelScheme
from src.schemes.relations import ChannelRelScheme
from src.database.queries.channel import (
    get_channel,
    get_channels,
    create_channel,
    change_channel,
)
from typing import List
from src.database.queries import get_session
from src.schemes.operator_channel_weights import OperatorChannelWeightScheme
from src.schemes.relations import OperatorChannelWeightRelScheme
from src.database.queries.channel import (
    get_operator_channel_weight,
    get_operator_channel_weights,
    create_operator_channel_weight,
    change_operator_channel_weight,
)

router = APIRouter(prefix="/channel", tags=["channel"])


@router.get("/{channel_id}/", response_model=ChannelRelScheme)
async def get_channel_handle(channel_id: int, session=Depends(get_session)):
    channel = await get_channel(channel_id, session)
    return channel


@router.get("/", response_model=List[ChannelScheme])
def get_channels_handle(channel: List[ChannelScheme] = Depends(get_channels)):
    return channel


@router.post("/", response_model=ChannelScheme)
def create_channel_handle(channel: ChannelScheme = Depends(create_channel)):
    return channel


@router.patch("/", response_model=ChannelScheme)
def change_channel_handle(channel: ChannelScheme = Depends(change_channel)):
    return channel


"""
 
 

"""


@router.get(
    "/operator_weight/{operator_channel_weight_id}/",
    response_model=OperatorChannelWeightRelScheme,
)
async def get_operator_channel_weight_handle(
    operator_channel_weight_id: int, session=Depends(get_session)
):
    operator_channel_weight = await get_operator_channel_weight(
        operator_channel_weight_id, session
    )
    return operator_channel_weight


@router.get("/operator_weight/", response_model=List[OperatorChannelWeightScheme])
def get_operator_channel_weights_handle(
    operator_channel_weight: List[OperatorChannelWeightScheme] = Depends(
        get_operator_channel_weights
    ),
):
    return operator_channel_weight


@router.post("/operator_weight/", response_model=OperatorChannelWeightScheme)
def create_operator_channel_weight_handle(
    operator_channel_weight: OperatorChannelWeightScheme = Depends(
        create_operator_channel_weight
    ),
):
    return operator_channel_weight


@router.patch("/operator_weight/ ", response_model=OperatorChannelWeightScheme)
def change_operator_channel_weight_handle(
    operator_channel_weight: OperatorChannelWeightScheme = Depends(
        change_operator_channel_weight
    ),
):
    return operator_channel_weight
