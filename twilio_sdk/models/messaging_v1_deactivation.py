from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class MessagingV1Deactivation(SdkBaseModel):
    redirect_to: OptionalNullable[str] = UNSET
    """Returns an authenticated url that redirects to a file containing the deactivated numbers for the requested day.
    This url is valid for up to two minutes."""


class MessagingV1DeactivationDict(TypedDict):
    redirect_to: NotRequired[str | None]
