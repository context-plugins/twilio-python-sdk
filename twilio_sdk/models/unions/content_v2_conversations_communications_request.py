from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..content_text_v2_conversations_communications_request import (
    ContentTextV2ConversationsCommunicationsRequest,
    ContentTextV2ConversationsCommunicationsRequestDict,
)
from ..content_transcription_v2_conversations_communications_request import (
    ContentTranscriptionV2ConversationsCommunicationsRequest,
    ContentTranscriptionV2ConversationsCommunicationsRequestDict,
)

ContentV2ConversationsCommunicationsRequest: TypeAlias = Annotated[
    (
        ContentTextV2ConversationsCommunicationsRequest
        | ContentTranscriptionV2ConversationsCommunicationsRequest
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]
"""The content of the Communication."""

ContentV2ConversationsCommunicationsRequestDict: TypeAlias = (
    ContentTextV2ConversationsCommunicationsRequestDict | ContentTranscriptionV2ConversationsCommunicationsRequestDict
)
