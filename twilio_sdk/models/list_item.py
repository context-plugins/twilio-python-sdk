from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListItem(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str
    item: str
    description: Optional[str] = UNSET


class ListItemDict(TypedDict):
    id: str
    item: str
    description: NotRequired[str]
