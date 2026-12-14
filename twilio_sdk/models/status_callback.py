from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .enums.method_status_callback import MethodStatusCallback, MethodStatusCallbackOrStr


class StatusCallback(SdkBaseModel):
    url: str
    """The destination URL for webhooks."""

    method: MethodStatusCallbackOrStr = MethodStatusCallback.POST
    """The HTTP method used to invoke the webhook URL."""


class StatusCallbackDict(TypedDict):
    url: str
    method: NotRequired[MethodStatusCallbackOrStr]
