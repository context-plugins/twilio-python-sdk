from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusConversationsV2OperationStatus(str, Enum):
    """Current status of the operation."""

    PENDING = "PENDING"
    RUNNING = "RUNNING"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusConversationsV2OperationStatusOrStr: TypeAlias = Annotated[
    StatusConversationsV2OperationStatus | str, open_enum_validator(StatusConversationsV2OperationStatus)
]
