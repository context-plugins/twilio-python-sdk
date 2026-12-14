from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.channel_variant_tyikiu import ChannelVariantTyikiuOrStr


class ConversationsV2ParticipantAddress(SdkBaseModel):
    address: str
    """The address value formatted according to channel type:
    - SMS/VOICE: E.164 phone number (such as "+18005550100")
    - WHATSAPP: Phone number with whatsapp prefix (such as "whatsapp:+18005550100")
    - RCS: Sender ID or phone number with rcs prefix (such as "rcs:brand_acme_agent" or "rcs:+18005550100")
    - CHAT: Customer-defined string identifier"""

    channel: ChannelVariantTyikiuOrStr
    """Channel type for the Participant address."""

    participant_id: Optional[str] = Field(default=UNSET, alias="participantId")
    """Participant ID associated with this address."""


class ConversationsV2ParticipantAddressDict(TypedDict):
    address: str
    channel: ChannelVariantTyikiuOrStr
    participant_id: NotRequired[str]
