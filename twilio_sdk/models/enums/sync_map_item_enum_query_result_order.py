from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SyncMapItemEnumQueryResultOrder(str, Enum):
    ASC = "asc"
    DESC = "desc"

    __str__ = str.__str__


SyncMapItemEnumQueryResultOrderOrStr: TypeAlias = Annotated[
    SyncMapItemEnumQueryResultOrder | str, open_enum_validator(SyncMapItemEnumQueryResultOrder)
]
