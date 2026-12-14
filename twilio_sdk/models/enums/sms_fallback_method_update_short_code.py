from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SmsFallbackMethodUpdateShortCode(str, Enum):
    """The HTTP method that we should use to call the ``sms_fallback_url``. Can be: ``GET`` or ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


SmsFallbackMethodUpdateShortCodeOrStr: TypeAlias = Annotated[
    SmsFallbackMethodUpdateShortCode | str, open_enum_validator(SmsFallbackMethodUpdateShortCode)
]
