from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SmsMethodApiV2010AccountShortCode(str, Enum):
    """The HTTP method we use to call the ``sms_url``. Can be: ``GET`` or ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


SmsMethodApiV2010AccountShortCodeOrStr: TypeAlias = Annotated[
    SmsMethodApiV2010AccountShortCode | str, open_enum_validator(SmsMethodApiV2010AccountShortCode)
]
