from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conversations_v2_patch_conversation_configuration import (
    ConversationsV2PatchConversationConfiguration,
    ConversationsV2PatchConversationConfigurationDict,
)
from .enums.status_v2_conversations_request import StatusV2ConversationsRequestOrStr


class V2ConversationsRequestPatchConversationById(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the Conversation."""

    status: Optional[StatusV2ConversationsRequestOrStr] = UNSET
    """The state of the Conversation."""

    configuration: Optional[ConversationsV2PatchConversationConfiguration] = UNSET
    """Partial configuration update for an existing conversation. Only statusCallbacks can be modified."""


class V2ConversationsRequestPatchConversationByIdDict(TypedDict):
    name: NotRequired[str]
    status: NotRequired[StatusV2ConversationsRequestOrStr]
    configuration: NotRequired[ConversationsV2PatchConversationConfigurationDict]
