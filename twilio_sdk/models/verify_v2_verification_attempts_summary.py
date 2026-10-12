from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class VerifyV2VerificationAttemptsSummary(SdkBaseModel):
    total_attempts: int = 0
    """Total of attempts made according to the provided filters"""

    total_converted: int = 0
    """Total of attempts made that were confirmed by the end user, according to the provided filters."""

    total_unconverted: int = 0
    """Total of attempts made that were not confirmed by the end user, according to the provided filters."""

    conversion_rate_percentage: OptionalNullable[str] = UNSET
    """Percentage of the confirmed messages over the total, defined by (total_converted/total_attempts)*100."""

    url: OptionalNullable[str] = UNSET


class VerifyV2VerificationAttemptsSummaryDict(TypedDict):
    total_attempts: NotRequired[int]
    total_converted: NotRequired[int]
    total_unconverted: NotRequired[int]
    conversion_rate_percentage: NotRequired[str | None]
    url: NotRequired[str | None]
