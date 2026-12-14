from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListConversationByAccount(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    CLOSED = "CLOSED"

    __str__ = str.__str__


StatusListConversationByAccountOrStr: TypeAlias = Annotated[
    StatusListConversationByAccount | str, open_enum_validator(StatusListConversationByAccount)
]
