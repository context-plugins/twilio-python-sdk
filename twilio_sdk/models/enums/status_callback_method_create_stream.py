from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCallbackMethodCreateStream(str, Enum):
    """The HTTP method Twilio uses when sending ``status_callback`` requests. Possible values are ``GET`` and ``POST``.
    Default is ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


StatusCallbackMethodCreateStreamOrStr: TypeAlias = Annotated[
    StatusCallbackMethodCreateStream | str, open_enum_validator(StatusCallbackMethodCreateStream)
]
