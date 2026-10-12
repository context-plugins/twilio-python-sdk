from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .enums.method21 import Method21, Method21OrStr


class StatusCallback1(SdkBaseModel):
    url: str
    method: Method21OrStr = Method21.POST


class StatusCallback1Dict(TypedDict):
    url: str
    method: NotRequired[Method21OrStr]
