from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_status_override_info import StatusStatusOverrideInfoOrStr


class StatusOverrideInfo(SdkBaseModel):
    """The override status of the country for the sender Id"""

    status: Optional[StatusStatusOverrideInfoOrStr] = UNSET


class StatusOverrideInfoDict(TypedDict):
    status: NotRequired[StatusStatusOverrideInfoOrStr]
