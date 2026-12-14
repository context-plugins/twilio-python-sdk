from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SmsMethodTwilioNumbers(str, Enum):
    """The HTTP method that should be used to request the SmsUrl. Must be either ``GET`` or ``POST``. This will be
    copied onto the IncomingPhoneNumber resource."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


SmsMethodTwilioNumbersOrStr: TypeAlias = Annotated[
    SmsMethodTwilioNumbers | str, open_enum_validator(SmsMethodTwilioNumbers)
]
