from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContentTextV2ConversationsCommunicationsRequest(SdkBaseModel):
    type_: Literal["TEXT"] = Field(default="TEXT", alias="type")
    text: str


class ContentTextV2ConversationsCommunicationsRequestDict(TypedDict):
    type_: Literal["TEXT"]
    text: str
