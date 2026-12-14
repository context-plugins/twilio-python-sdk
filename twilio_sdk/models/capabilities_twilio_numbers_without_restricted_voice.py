from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapabilitiesTwilioNumbersWithoutRestrictedVoice(SdkBaseModel):
    """A mapping of capabilities this hosted phone number will have enabled on Twilio's platform."""

    mms: Optional[bool] = UNSET
    sms: Optional[bool] = UNSET
    voice: Optional[bool] = UNSET
    fax: Optional[bool] = UNSET


class CapabilitiesTwilioNumbersWithoutRestrictedVoiceDict(TypedDict):
    mms: NotRequired[bool]
    sms: NotRequired[bool]
    voice: NotRequired[bool]
    fax: NotRequired[bool]
