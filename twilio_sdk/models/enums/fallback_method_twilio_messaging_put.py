from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FallbackMethodTwilioMessagingPut(str, Enum):
    """The HTTP method for the fallback webhook."""

    POST = "POST"
    PUT = "PUT"

    __str__ = str.__str__


FallbackMethodTwilioMessagingPutOrStr: TypeAlias = Annotated[
    FallbackMethodTwilioMessagingPut | str, open_enum_validator(FallbackMethodTwilioMessagingPut)
]
