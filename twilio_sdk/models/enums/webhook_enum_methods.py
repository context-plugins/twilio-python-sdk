from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WebhookEnumMethods(str, Enum):
    """The method to be used when calling the webhook's URL."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


WebhookEnumMethodsOrStr: TypeAlias = Annotated[WebhookEnumMethods | str, open_enum_validator(WebhookEnumMethods)]
