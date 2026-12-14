from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SmsFallbackMethodVariantUfzvvc(str, Enum):
    """The HTTP method that we should use to call ``sms_fallback_url``. Can be: ``GET`` or ``POST`` and defaults to
    ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


SmsFallbackMethodVariantUfzvvcOrStr: TypeAlias = Annotated[
    SmsFallbackMethodVariantUfzvvc | str, open_enum_validator(SmsFallbackMethodVariantUfzvvc)
]
