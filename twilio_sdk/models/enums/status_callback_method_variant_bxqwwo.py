from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCallbackMethodVariantBxqwwo(str, Enum):
    """The http method for the status_callback (one of GET, POST)."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


StatusCallbackMethodVariantBxqwwoOrStr: TypeAlias = Annotated[
    StatusCallbackMethodVariantBxqwwo | str, open_enum_validator(StatusCallbackMethodVariantBxqwwo)
]
