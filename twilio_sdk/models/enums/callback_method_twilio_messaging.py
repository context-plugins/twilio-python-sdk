from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CallbackMethodTwilioMessaging(str, Enum):
    """The HTTP method for the webhook."""

    POST = "POST"
    PUT = "PUT"

    __str__ = str.__str__


CallbackMethodTwilioMessagingOrStr: TypeAlias = Annotated[
    CallbackMethodTwilioMessaging | str, open_enum_validator(CallbackMethodTwilioMessaging)
]
