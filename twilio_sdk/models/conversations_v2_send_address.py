from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.channel_conversations_v2_send_address import ChannelConversationsV2SendAddressOrStr


class ConversationsV2SendAddress(SdkBaseModel):
    address: str
    """The address value formatted according to channel type:
    - SMS: E.164 phone number (such as "+18005550100")
    - WHATSAPP: Phone number with whatsapp prefix (such as "whatsapp:+18005550100")
    - RCS: Sender ID or phone number with rcs prefix (such as "rcs:brand_acme_agent" or "rcs:+18005550100")
    - CHAT: Customer-defined string identifier"""

    channel: ChannelConversationsV2SendAddressOrStr
    """Channel type for sending communications. Note: VOICE is receive-only and not supported for send operations."""

    participant_id: Optional[str] = Field(default=UNSET, alias="participantId")
    """Optional Participant ID. If omitted, the system will resolve or create the participant based on address and
    channel."""


class ConversationsV2SendAddressDict(TypedDict):
    address: str
    channel: ChannelConversationsV2SendAddressOrStr
    participant_id: NotRequired[str]
