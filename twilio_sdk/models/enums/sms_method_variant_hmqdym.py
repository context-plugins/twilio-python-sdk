from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SmsMethodVariantHmqdym(str, Enum):
    """The HTTP method we should use to call ``sms_url``. Can be: ``GET`` or ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


SmsMethodVariantHmqdymOrStr: TypeAlias = Annotated[
    SmsMethodVariantHmqdym | str, open_enum_validator(SmsMethodVariantHmqdym)
]
