from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCallbackMethodTwilioVideo(str, Enum):
    """The HTTP method used to call ``status_callback``. Can be: ``POST`` or ``GET``, defaults to ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


StatusCallbackMethodTwilioVideoOrStr: TypeAlias = Annotated[
    StatusCallbackMethodTwilioVideo | str, open_enum_validator(StatusCallbackMethodTwilioVideo)
]
