from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfigurationWebhookEnumMethod(str, Enum):
    """The HTTP method to be used when sending a webhook request."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


ConfigurationWebhookEnumMethodOrStr: TypeAlias = Annotated[
    ConfigurationWebhookEnumMethod | str, open_enum_validator(ConfigurationWebhookEnumMethod)
]
