from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCallbackMethodUpdateCall(str, Enum):
    """The HTTP method we should use when requesting the ``status_callback`` URL. Can be: ``GET`` or ``POST`` and the
    default is ``POST``. If an ``application_sid`` parameter is present, this parameter is ignored."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


StatusCallbackMethodUpdateCallOrStr: TypeAlias = Annotated[
    StatusCallbackMethodUpdateCall | str, open_enum_validator(StatusCallbackMethodUpdateCall)
]
