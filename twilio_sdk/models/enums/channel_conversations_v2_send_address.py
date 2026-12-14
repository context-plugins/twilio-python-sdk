from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelConversationsV2SendAddress(str, Enum):
    """Channel type for sending communications. Note: VOICE is receive-only and not supported for send operations."""

    SMS = "SMS"
    RCS = "RCS"
    WHATSAPP = "WHATSAPP"
    CHAT = "CHAT"

    __str__ = str.__str__


ChannelConversationsV2SendAddressOrStr: TypeAlias = Annotated[
    ChannelConversationsV2SendAddress | str, open_enum_validator(ChannelConversationsV2SendAddress)
]
