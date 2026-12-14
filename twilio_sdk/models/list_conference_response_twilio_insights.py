from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .insights_v1_conference import InsightsV1Conference, InsightsV1ConferenceDict
from .meta import Meta, MetaDict


class ListConferenceResponseTwilioInsights(SdkBaseModel):
    conferences: Optional[list[InsightsV1Conference]] = UNSET
    meta: Optional[Meta] = UNSET


class ListConferenceResponseTwilioInsightsDict(TypedDict):
    conferences: NotRequired[list[InsightsV1ConferenceDict]]
    meta: NotRequired[MetaDict]
