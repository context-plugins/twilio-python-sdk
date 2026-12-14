from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelConversationOrchestrator(str, Enum):
    """The channel for Communication."""

    VOICE = "VOICE"
    SMS = "SMS"
    RCS = "RCS"
    WHATSAPP = "WHATSAPP"
    CHAT = "CHAT"

    __str__ = str.__str__


ChannelConversationOrchestratorOrStr: TypeAlias = Annotated[
    ChannelConversationOrchestrator | str, open_enum_validator(ChannelConversationOrchestrator)
]
