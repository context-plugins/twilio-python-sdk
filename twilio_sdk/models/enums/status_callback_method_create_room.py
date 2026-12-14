from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCallbackMethodCreateRoom(str, Enum):
    """The HTTP method Twilio should use to call ``status_callback``. Can be ``POST`` or ``GET``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


StatusCallbackMethodCreateRoomOrStr: TypeAlias = Annotated[
    StatusCallbackMethodCreateRoom | str, open_enum_validator(StatusCallbackMethodCreateRoom)
]
