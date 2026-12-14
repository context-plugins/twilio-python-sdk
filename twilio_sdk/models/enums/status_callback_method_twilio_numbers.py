from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCallbackMethodTwilioNumbers(str, Enum):
    """Optional. The Status Callback Method attached to the IncomingPhoneNumber resource."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


StatusCallbackMethodTwilioNumbersOrStr: TypeAlias = Annotated[
    StatusCallbackMethodTwilioNumbers | str, open_enum_validator(StatusCallbackMethodTwilioNumbers)
]
