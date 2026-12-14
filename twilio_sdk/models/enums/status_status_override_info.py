from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStatusOverrideInfo(str, Enum):
    LIVE = "LIVE"
    NOT_LIVE = "NOT_LIVE"

    __str__ = str.__str__


StatusStatusOverrideInfoOrStr: TypeAlias = Annotated[
    StatusStatusOverrideInfo | str, open_enum_validator(StatusStatusOverrideInfo)
]
