from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SmsMethodUpdateShortCode(str, Enum):
    """The HTTP method we should use when calling the ``sms_url``. Can be: ``GET`` or ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


SmsMethodUpdateShortCodeOrStr: TypeAlias = Annotated[
    SmsMethodUpdateShortCode | str, open_enum_validator(SmsMethodUpdateShortCode)
]
