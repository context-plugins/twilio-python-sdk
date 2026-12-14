from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WhatsAppTypingIndicatorRequest(SdkBaseModel):
    """Typing indicator request for WhatsApp channel. Requires a messageId from a recent inbound message."""

    channel: Literal["WHATSAPP"] = "WHATSAPP"
    """The messaging channel. Must be "WHATSAPP"."""

    message_id: str = Field(alias="messageId")
    """The SID of a recent inbound message from the recipient. Must be an SM or MM SID format."""


class WhatsAppTypingIndicatorRequestDict(TypedDict):
    channel: Literal["WHATSAPP"]
    message_id: str
