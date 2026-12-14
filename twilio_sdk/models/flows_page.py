from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flows_page_component import FlowsPageComponent, FlowsPageComponentDict


class FlowsPage(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str
    next_page_id: Optional[str] = UNSET
    title: str
    subtitle: Optional[str] = UNSET
    layout: list[FlowsPageComponent]


class FlowsPageDict(TypedDict):
    id: str
    next_page_id: NotRequired[str]
    title: str
    subtitle: NotRequired[str]
    layout: list[FlowsPageComponentDict]
