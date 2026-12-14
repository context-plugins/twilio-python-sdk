from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeConversationOrchestrator(str, Enum):
    """Type of Participant in the Conversation."""

    HUMAN_AGENT = "HUMAN_AGENT"
    CUSTOMER = "CUSTOMER"
    AI_AGENT = "AI_AGENT"
    AGENT = "AGENT"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


TypeConversationOrchestratorOrStr: TypeAlias = Annotated[
    TypeConversationOrchestrator | str, open_enum_validator(TypeConversationOrchestrator)
]
