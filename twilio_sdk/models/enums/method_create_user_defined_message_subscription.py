from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MethodCreateUserDefinedMessageSubscription(str, Enum):
    """The HTTP method Twilio will use when requesting the above ``Url``. Either ``GET`` or ``POST``. Default is
    ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


MethodCreateUserDefinedMessageSubscriptionOrStr: TypeAlias = Annotated[
    MethodCreateUserDefinedMessageSubscription | str, open_enum_validator(MethodCreateUserDefinedMessageSubscription)
]
