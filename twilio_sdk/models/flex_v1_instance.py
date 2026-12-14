from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_twilio_flex import StatusTwilioFlexOrStr


class FlexV1Instance(SdkBaseModel):
    flex_instance_sid: Optional[str] = UNSET
    account_sid: Optional[str] = UNSET
    status: Optional[StatusTwilioFlexOrStr] = UNSET
    date_created: Optional[RFC3339DateTime] = UNSET
    date_updated: Optional[RFC3339DateTime] = UNSET


class FlexV1InstanceDict(TypedDict):
    flex_instance_sid: NotRequired[str]
    account_sid: NotRequired[str]
    status: NotRequired[StatusTwilioFlexOrStr]
    date_created: NotRequired[RFC3339DateTime]
    date_updated: NotRequired[RFC3339DateTime]
