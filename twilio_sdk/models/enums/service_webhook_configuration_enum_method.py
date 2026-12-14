from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceWebhookConfigurationEnumMethod(str, Enum):
    """The HTTP method to be used when sending a webhook request. One of ``GET`` or ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


ServiceWebhookConfigurationEnumMethodOrStr: TypeAlias = Annotated[
    ServiceWebhookConfigurationEnumMethod | str, open_enum_validator(ServiceWebhookConfigurationEnumMethod)
]
