from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class CallSummaryCrelayRateStats(SdkBaseModel):
    min: float = 0.0
    max: float = 0.0
    avg: float = 0.0


class CallSummaryCrelayRateStatsDict(TypedDict):
    min: NotRequired[float]
    max: NotRequired[float]
    avg: NotRequired[float]
