from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MethodStatusCallback(str, Enum):
    """The HTTP method used to invoke the webhook URL."""

    POST = "POST"
    GET = "GET"
    PUT = "PUT"
    DELETE = "DELETE"
    PATCH = "PATCH"

    __str__ = str.__str__


MethodStatusCallbackOrStr: TypeAlias = Annotated[MethodStatusCallback | str, open_enum_validator(MethodStatusCallback)]
