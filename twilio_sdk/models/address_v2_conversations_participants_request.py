from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.channel_variant_ywwvst import ChannelVariantYwwvstOrStr


class AddressV2ConversationsParticipantsRequest(SdkBaseModel):
    channel: ChannelVariantYwwvstOrStr
    address: str
    channel_id: Optional[str] = Field(default=UNSET, alias="channelId")


class AddressV2ConversationsParticipantsRequestDict(TypedDict):
    channel: ChannelVariantYwwvstOrStr
    address: str
    channel_id: NotRequired[str]
