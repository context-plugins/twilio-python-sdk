from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SmsFallbackMethodVariantNwcssz(str, Enum):
    """The HTTP method we should use to call ``sms_fallback_url``. Can be: ``GET`` or ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


SmsFallbackMethodVariantNwcsszOrStr: TypeAlias = Annotated[
    SmsFallbackMethodVariantNwcssz | str, open_enum_validator(SmsFallbackMethodVariantNwcssz)
]
