from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCallbackMethodVideoV1CompositionHook(str, Enum):
    """The HTTP method we should use to call ``status_callback``. Can be ``POST`` or ``GET`` and defaults to
    ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


StatusCallbackMethodVideoV1CompositionHookOrStr: TypeAlias = Annotated[
    StatusCallbackMethodVideoV1CompositionHook | str, open_enum_validator(StatusCallbackMethodVideoV1CompositionHook)
]
