from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..content_text import ContentText, ContentTextDict
from ..content_transcription import ContentTranscription, ContentTranscriptionDict

Content: TypeAlias = Annotated[ContentText | ContentTranscription | Unknown, Field(union_mode="left_to_right")]
"""The content of the Communication using type field for discrimination."""

ContentDict: TypeAlias = ContentTextDict | ContentTranscriptionDict
