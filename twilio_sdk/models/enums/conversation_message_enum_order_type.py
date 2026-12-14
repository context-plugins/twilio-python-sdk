from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConversationMessageEnumOrderType(str, Enum):
    ASC = "asc"
    DESC = "desc"

    __str__ = str.__str__


ConversationMessageEnumOrderTypeOrStr: TypeAlias = Annotated[
    ConversationMessageEnumOrderType | str, open_enum_validator(ConversationMessageEnumOrderType)
]
