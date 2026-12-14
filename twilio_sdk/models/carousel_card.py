from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .carousel_action import CarouselAction, CarouselActionDict


class CarouselCard(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    title: Optional[str] = UNSET
    body: str
    media: str
    actions: list[CarouselAction]


class CarouselCardDict(TypedDict):
    title: NotRequired[str]
    body: str
    media: str
    actions: list[CarouselActionDict]
