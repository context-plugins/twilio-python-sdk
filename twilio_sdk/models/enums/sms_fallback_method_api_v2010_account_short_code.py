from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SmsFallbackMethodApiV2010AccountShortCode(str, Enum):
    """The HTTP method we use to call the ``sms_fallback_url``. Can be: ``GET`` or ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


SmsFallbackMethodApiV2010AccountShortCodeOrStr: TypeAlias = Annotated[
    SmsFallbackMethodApiV2010AccountShortCode | str, open_enum_validator(SmsFallbackMethodApiV2010AccountShortCode)
]
