from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MethodConversationOrchestrator(str, Enum):
    """HTTP method used to invoke the webhook URL."""

    POST = "POST"
    GET = "GET"

    __str__ = str.__str__


MethodConversationOrchestratorOrStr: TypeAlias = Annotated[
    MethodConversationOrchestrator | str, open_enum_validator(MethodConversationOrchestrator)
]
