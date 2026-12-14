from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InboundMethod(str, Enum):
    """The HTTP method we use to call ``inbound_request_url``. Can be ``GET`` or ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


InboundMethodOrStr: TypeAlias = Annotated[InboundMethod | str, open_enum_validator(InboundMethod)]
