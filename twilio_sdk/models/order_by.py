from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.direction import DirectionOrStr


class OrderBy(SdkBaseModel):
    field: Optional[str] = UNSET
    """Dimension or measure to order by"""

    direction: Optional[DirectionOrStr] = UNSET
    """Sort order direction, ascending or descending"""


class OrderByDict(TypedDict):
    field: NotRequired[str]
    direction: NotRequired[DirectionOrStr]
