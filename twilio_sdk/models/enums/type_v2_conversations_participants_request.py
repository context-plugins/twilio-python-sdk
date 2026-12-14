from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeV2ConversationsParticipantsRequest(str, Enum):
    HUMAN_AGENT = "HUMAN_AGENT"
    CUSTOMER = "CUSTOMER"
    AI_AGENT = "AI_AGENT"
    AGENT = "AGENT"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


TypeV2ConversationsParticipantsRequestOrStr: TypeAlias = Annotated[
    TypeV2ConversationsParticipantsRequest | str, open_enum_validator(TypeV2ConversationsParticipantsRequest)
]
