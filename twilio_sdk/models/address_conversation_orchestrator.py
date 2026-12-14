from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.channel_address import ChannelAddressOrStr


class AddressConversationOrchestrator(SdkBaseModel):
    channel: ChannelAddressOrStr
    address: str
    channel_id: Optional[str] = Field(default=UNSET, alias="channelId")


class AddressConversationOrchestratorDict(TypedDict):
    channel: ChannelAddressOrStr
    address: str
    channel_id: NotRequired[str]
