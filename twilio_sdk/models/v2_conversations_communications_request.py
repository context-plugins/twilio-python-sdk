from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .author import Author, AuthorDict
from .recipient_v2_conversations_communications_request import (
    RecipientV2ConversationsCommunicationsRequest,
    RecipientV2ConversationsCommunicationsRequestDict,
)
from .unions.content_v2_conversations_communications_request import (
    ContentV2ConversationsCommunicationsRequest,
    ContentV2ConversationsCommunicationsRequestDict,
)


class V2ConversationsCommunicationsRequest(SdkBaseModel):
    author: Author
    content: ContentV2ConversationsCommunicationsRequest
    """The content of the Communication."""

    channel_id: Optional[str] = Field(default=UNSET, alias="channelId")
    recipients: list[RecipientV2ConversationsCommunicationsRequest]


class V2ConversationsCommunicationsRequestDict(TypedDict):
    author: AuthorDict
    content: ContentV2ConversationsCommunicationsRequestDict
    channel_id: NotRequired[str]
    recipients: list[RecipientV2ConversationsCommunicationsRequestDict]
