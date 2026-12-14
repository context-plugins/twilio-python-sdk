from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelConversationsV2CommunicationEndpoint(str, Enum):
    """Channel type. Required when participantId has multiple addresses or when using explicit address."""

    SMS = "SMS"
    RCS = "RCS"
    WHATSAPP = "WHATSAPP"
    CHAT = "CHAT"

    __str__ = str.__str__


ChannelConversationsV2CommunicationEndpointOrStr: TypeAlias = Annotated[
    ChannelConversationsV2CommunicationEndpoint | str, open_enum_validator(ChannelConversationsV2CommunicationEndpoint)
]
