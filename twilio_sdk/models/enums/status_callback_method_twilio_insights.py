from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCallbackMethodTwilioInsights(str, Enum):
    """HTTP method provided for status callback URL."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


StatusCallbackMethodTwilioInsightsOrStr: TypeAlias = Annotated[
    StatusCallbackMethodTwilioInsights | str, open_enum_validator(StatusCallbackMethodTwilioInsights)
]
