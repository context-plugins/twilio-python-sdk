from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelConversationsV2SendMessageParticipant(str, Enum):
    """Channel type for address resolution."""

    VOICE = "VOICE"
    SMS = "SMS"
    RCS = "RCS"
    WHATSAPP = "WHATSAPP"
    CHAT = "CHAT"

    __str__ = str.__str__


ChannelConversationsV2SendMessageParticipantOrStr: TypeAlias = Annotated[
    ChannelConversationsV2SendMessageParticipant | str,
    open_enum_validator(ChannelConversationsV2SendMessageParticipant),
]
