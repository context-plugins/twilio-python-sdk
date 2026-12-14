from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MessageEnumRiskCheck(str, Enum):
    """Include this parameter with a value of ``disable`` to skip any kind of risk check on the respective message
    request."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


MessageEnumRiskCheckOrStr: TypeAlias = Annotated[MessageEnumRiskCheck | str, open_enum_validator(MessageEnumRiskCheck)]
