from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InboundMethodVariantZzbjka(str, Enum):
    """The HTTP method we should use to call ``inbound_request_url``. Can be ``GET`` or ``POST`` and the default is
    ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


InboundMethodVariantZzbjkaOrStr: TypeAlias = Annotated[
    InboundMethodVariantZzbjka | str, open_enum_validator(InboundMethodVariantZzbjka)
]
