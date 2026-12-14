from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCallbackMethodVariantXpqrof(str, Enum):
    """The HTTP method we should use to call ``status_callback``. Can be: ``POST`` or ``GET`` and the default is
    ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


StatusCallbackMethodVariantXpqrofOrStr: TypeAlias = Annotated[
    StatusCallbackMethodVariantXpqrof | str, open_enum_validator(StatusCallbackMethodVariantXpqrof)
]
