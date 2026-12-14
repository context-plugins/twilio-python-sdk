from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .conversations_v2_conversation import ConversationsV2Conversation, ConversationsV2ConversationDict
from .meta_conversation_orchestrator import MetaConversationOrchestrator, MetaConversationOrchestratorDict


class V2ConversationsResponse(SdkBaseModel):
    conversations: list[ConversationsV2Conversation]
    meta: MetaConversationOrchestrator


class V2ConversationsResponseDict(TypedDict):
    conversations: list[ConversationsV2ConversationDict]
    meta: MetaConversationOrchestratorDict
