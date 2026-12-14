from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CallbackMethodVariantLspxyo(str, Enum):
    """The HTTP method we should use to call ``callback_url``. Can be: ``GET`` or ``POST`` and the default is
    ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


CallbackMethodVariantLspxyoOrStr: TypeAlias = Annotated[
    CallbackMethodVariantLspxyo | str, open_enum_validator(CallbackMethodVariantLspxyo)
]
