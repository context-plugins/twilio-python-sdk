from __future__ import annotations

from typing import Literal

from pydantic import ConfigDict, Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AuthenticationAction(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    type_: Literal["COPY_CODE"] = Field(default="COPY_CODE", alias="type")
    copy_code_text: str


class AuthenticationActionDict(TypedDict):
    type_: Literal["COPY_CODE"]
    copy_code_text: str
