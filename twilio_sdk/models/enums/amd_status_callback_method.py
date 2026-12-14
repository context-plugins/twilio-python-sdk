from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AmdStatusCallbackMethod(str, Enum):
    """The HTTP method we should use when calling the ``amd_status_callback`` URL. Can be: ``GET`` or ``POST`` and the
    default is ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


AmdStatusCallbackMethodOrStr: TypeAlias = Annotated[
    AmdStatusCallbackMethod | str, open_enum_validator(AmdStatusCallbackMethod)
]
