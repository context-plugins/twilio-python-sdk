from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_twilio_insights import TypeTwilioInsightsOrStr


class InterruptEvent(SdkBaseModel):
    type_: Optional[TypeTwilioInsightsOrStr] = Field(default=UNSET, alias="type")
    """Type of interruption event."""


class InterruptEventDict(TypedDict):
    type_: NotRequired[TypeTwilioInsightsOrStr]
