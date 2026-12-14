from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCallbackMethodVideoV1Room(str, Enum):
    """The HTTP method Twilio uses to call ``status_callback``. Can be ``POST`` or ``GET`` and defaults to ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


StatusCallbackMethodVideoV1RoomOrStr: TypeAlias = Annotated[
    StatusCallbackMethodVideoV1Room | str, open_enum_validator(StatusCallbackMethodVideoV1Room)
]
