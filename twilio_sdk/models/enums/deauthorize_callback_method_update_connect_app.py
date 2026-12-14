from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeauthorizeCallbackMethodUpdateConnectApp(str, Enum):
    """The HTTP method to use when calling ``deauthorize_callback_url``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


DeauthorizeCallbackMethodUpdateConnectAppOrStr: TypeAlias = Annotated[
    DeauthorizeCallbackMethodUpdateConnectApp | str, open_enum_validator(DeauthorizeCallbackMethodUpdateConnectApp)
]
