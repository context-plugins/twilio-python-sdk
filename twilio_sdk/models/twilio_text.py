from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TwilioText(SdkBaseModel):
    """Type containing only plain text-based content"""

    model_config = ConfigDict(extra="forbid")

    body: str


class TwilioTextDict(TypedDict):
    body: str
