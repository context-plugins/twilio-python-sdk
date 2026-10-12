from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .enums.amd_status_callback_method import AmdStatusCallbackMethod, AmdStatusCallbackMethodOrStr


class ConversationsV2StatusCallbackConfig(SdkBaseModel):
    """Default webhook configuration for Conversation-level events under this Configuration."""

    url: str
    """Destination URL for webhooks."""

    method: AmdStatusCallbackMethodOrStr = AmdStatusCallbackMethod.POST
    """HTTP method used to invoke the webhook URL."""


class ConversationsV2StatusCallbackConfigDict(TypedDict):
    url: str
    method: NotRequired[AmdStatusCallbackMethodOrStr]
