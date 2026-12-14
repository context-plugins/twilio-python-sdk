from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VoiceFallbackMethodVariantVdnibm(str, Enum):
    """The HTTP method that we should use to call ``voice_fallback_url``. Can be: ``GET`` or ``POST`` and defaults to
    ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


VoiceFallbackMethodVariantVdnibmOrStr: TypeAlias = Annotated[
    VoiceFallbackMethodVariantVdnibm | str, open_enum_validator(VoiceFallbackMethodVariantVdnibm)
]
