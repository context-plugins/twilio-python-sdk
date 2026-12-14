from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MethodStatusCallbackV2ControlPlaneConfigurationsRequest(str, Enum):
    POST = "POST"
    GET = "GET"
    PUT = "PUT"
    DELETE = "DELETE"
    PATCH = "PATCH"

    __str__ = str.__str__


MethodStatusCallbackV2ControlPlaneConfigurationsRequestOrStr: TypeAlias = Annotated[
    MethodStatusCallbackV2ControlPlaneConfigurationsRequest | str,
    open_enum_validator(MethodStatusCallbackV2ControlPlaneConfigurationsRequest),
]
