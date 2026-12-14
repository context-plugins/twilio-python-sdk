from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FallbackMethodTwilioMessaging(str, Enum):
    """The HTTP method we use to call ``fallback_url``. Can be: ``GET`` or ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


FallbackMethodTwilioMessagingOrStr: TypeAlias = Annotated[
    FallbackMethodTwilioMessaging | str, open_enum_validator(FallbackMethodTwilioMessaging)
]
