from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MethodUpdateMember(str, Enum):
    """How to pass the update request data. Can be ``GET`` or ``POST`` and the default is ``POST``. ``POST`` sends the
    data as encoded form data and ``GET`` sends the data as query parameters."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


MethodUpdateMemberOrStr: TypeAlias = Annotated[MethodUpdateMember | str, open_enum_validator(MethodUpdateMember)]
