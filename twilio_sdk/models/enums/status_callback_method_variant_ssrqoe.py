from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCallbackMethodVariantSsrqoe(str, Enum):
    """The HTTP method we should use to call ``status_callback``. Can be: ``GET`` or ``POST`` and defaults to
    ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


StatusCallbackMethodVariantSsrqoeOrStr: TypeAlias = Annotated[
    StatusCallbackMethodVariantSsrqoe | str, open_enum_validator(StatusCallbackMethodVariantSsrqoe)
]
