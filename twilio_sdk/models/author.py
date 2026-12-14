from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.channel_variant_ywwvst import ChannelVariantYwwvstOrStr


class Author(SdkBaseModel):
    address: str
    channel: ChannelVariantYwwvstOrStr
    participant_id: Optional[str] = Field(default=UNSET, alias="participantId")


class AuthorDict(TypedDict):
    address: str
    channel: ChannelVariantYwwvstOrStr
    participant_id: NotRequired[str]
