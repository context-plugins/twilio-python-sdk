from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapabilitiesTwilioProxy(SdkBaseModel):
    """The capabilities of the phone number."""

    fax: Optional[bool] = UNSET
    mms: Optional[bool] = UNSET
    sms: Optional[bool] = UNSET
    voice: Optional[bool] = UNSET


class CapabilitiesTwilioProxyDict(TypedDict):
    fax: NotRequired[bool]
    mms: NotRequired[bool]
    sms: NotRequired[bool]
    voice: NotRequired[bool]
