from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TwilioSchedule(SdkBaseModel):
    """twilio/schedule templates allow us to send a message with a schedule with different time slots"""

    model_config = ConfigDict(extra="forbid")

    id: str
    title: str
    time_slots: str = Field(alias="timeSlots")


class TwilioScheduleDict(TypedDict):
    id: str
    title: str
    time_slots: str
