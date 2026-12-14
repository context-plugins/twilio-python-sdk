from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FallbackMethodVariantOpplbm(str, Enum):
    """The HTTP method we should use to call ``fallback_url``. Can be: ``GET`` or ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


FallbackMethodVariantOpplbmOrStr: TypeAlias = Annotated[
    FallbackMethodVariantOpplbm | str, open_enum_validator(FallbackMethodVariantOpplbm)
]
