from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .enums.method_conversation_orchestrator import MethodConversationOrchestrator, MethodConversationOrchestratorOrStr


class ConversationsV2StatusCallbackConfig(SdkBaseModel):
    """Default webhook configuration for Conversation-level events under this Configuration."""

    url: str
    """Destination URL for webhooks."""

    method: MethodConversationOrchestratorOrStr = MethodConversationOrchestrator.POST
    """HTTP method used to invoke the webhook URL."""


class ConversationsV2StatusCallbackConfigDict(TypedDict):
    url: str
    method: NotRequired[MethodConversationOrchestratorOrStr]
