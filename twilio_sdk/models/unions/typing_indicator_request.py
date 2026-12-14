from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Tag

from ...core import Unknown, WireDiscriminator
from ..apple_typing_indicator_request import AppleTypingIndicatorRequest, AppleTypingIndicatorRequestDict
from ..whats_app_typing_indicator_request import WhatsAppTypingIndicatorRequest, WhatsAppTypingIndicatorRequestDict

TypingIndicatorRequest: TypeAlias = Annotated[
    (
        Annotated[WhatsAppTypingIndicatorRequest, Tag("WHATSAPP")]
        | Annotated[AppleTypingIndicatorRequest, Tag("APPLE")]
        | Unknown
    ),
    WireDiscriminator("channel"),
]
"""Request body for sending a typing indicator. The schema varies by channel. Use the ``channel`` field to determine
which properties are required."""

TypingIndicatorRequestDict: TypeAlias = WhatsAppTypingIndicatorRequestDict | AppleTypingIndicatorRequestDict
