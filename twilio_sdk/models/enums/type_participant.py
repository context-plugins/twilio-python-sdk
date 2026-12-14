from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeParticipant(str, Enum):
    """Type of Participant in the Conversation."""

    HUMAN_AGENT = "HUMAN_AGENT"
    CUSTOMER = "CUSTOMER"
    AI_AGENT = "AI_AGENT"

    __str__ = str.__str__


TypeParticipantOrStr: TypeAlias = Annotated[TypeParticipant | str, open_enum_validator(TypeParticipant)]
