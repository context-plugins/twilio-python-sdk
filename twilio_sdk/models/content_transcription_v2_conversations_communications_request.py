from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transcription_content_transcription import (
    TranscriptionContentTranscription,
    TranscriptionContentTranscriptionDict,
)


class ContentTranscriptionV2ConversationsCommunicationsRequest(SdkBaseModel):
    type_: Literal["TRANSCRIPTION"] = Field(default="TRANSCRIPTION", alias="type")
    text: str
    transcription: Optional[TranscriptionContentTranscription] = UNSET


class ContentTranscriptionV2ConversationsCommunicationsRequestDict(TypedDict):
    type_: Literal["TRANSCRIPTION"]
    text: str
    transcription: NotRequired[TranscriptionContentTranscriptionDict]
