from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta import Meta, MetaDict
from .video_v1_recording import VideoV1Recording, VideoV1RecordingDict


class ListRecordingResponseTwilioVideo(SdkBaseModel):
    recordings: Optional[list[VideoV1Recording]] = UNSET
    meta: Optional[Meta] = UNSET


class ListRecordingResponseTwilioVideoDict(TypedDict):
    recordings: NotRequired[list[VideoV1RecordingDict]]
    meta: NotRequired[MetaDict]
