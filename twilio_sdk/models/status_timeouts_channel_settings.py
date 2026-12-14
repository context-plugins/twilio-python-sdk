from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StatusTimeoutsChannelSettings(SdkBaseModel):
    inactive: Optional[int] = UNSET
    closed: Optional[int] = UNSET


class StatusTimeoutsChannelSettingsDict(TypedDict):
    inactive: NotRequired[int]
    closed: NotRequired[int]
