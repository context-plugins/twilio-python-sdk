from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_v2_conversations_request import StatusV2ConversationsRequestOrStr


class V2ConversationsRequestUpdateConversationById(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the Conversation."""

    status: StatusV2ConversationsRequestOrStr
    """The state of the Conversation."""


class V2ConversationsRequestUpdateConversationByIdDict(TypedDict):
    name: NotRequired[str]
    status: StatusV2ConversationsRequestOrStr
