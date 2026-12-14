from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TranscriptionContentTranscription(SdkBaseModel):
    channel: Optional[int] = UNSET
    confidence: Optional[float] = UNSET
    engine: Optional[str] = UNSET


class TranscriptionContentTranscriptionDict(TypedDict):
    channel: NotRequired[int]
    confidence: NotRequired[float]
    engine: NotRequired[str]
