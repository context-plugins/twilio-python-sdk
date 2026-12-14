from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address_v2_conversations_participants_request import (
    AddressV2ConversationsParticipantsRequest,
    AddressV2ConversationsParticipantsRequestDict,
)
from .enums.type_v2_conversations_participants_request import TypeV2ConversationsParticipantsRequestOrStr


class V2ConversationsParticipantsRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    type_: Optional[TypeV2ConversationsParticipantsRequestOrStr] = Field(default=UNSET, alias="type")
    profile_id: Optional[str] = Field(default=UNSET, alias="profileId")
    addresses: list[AddressV2ConversationsParticipantsRequest]


class V2ConversationsParticipantsRequestDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[TypeV2ConversationsParticipantsRequestOrStr]
    profile_id: NotRequired[str]
    addresses: list[AddressV2ConversationsParticipantsRequestDict]
