from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusV2ConversationsRequest(str, Enum):
    """The state of the Conversation."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    CLOSED = "CLOSED"

    __str__ = str.__str__


StatusV2ConversationsRequestOrStr: TypeAlias = Annotated[
    StatusV2ConversationsRequest | str, open_enum_validator(StatusV2ConversationsRequest)
]
