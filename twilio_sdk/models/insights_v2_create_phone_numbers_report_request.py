from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .phone_number_report_filter import PhoneNumberReportFilter, PhoneNumberReportFilterDict
from .time_range_insights_v2_create_phone_numbers_report_request import (
    TimeRangeInsightsV2CreatePhoneNumbersReportRequest,
    TimeRangeInsightsV2CreatePhoneNumbersReportRequestDict,
)


class InsightsV2CreatePhoneNumbersReportRequest(SdkBaseModel):
    time_range: Optional[TimeRangeInsightsV2CreatePhoneNumbersReportRequest] = UNSET
    filters: Optional[list[PhoneNumberReportFilter]] = UNSET
    size: int = 1000
    """The number of max available top Phone Numbers to generate."""


class InsightsV2CreatePhoneNumbersReportRequestDict(TypedDict):
    time_range: NotRequired[TimeRangeInsightsV2CreatePhoneNumbersReportRequestDict]
    filters: NotRequired[list[PhoneNumberReportFilterDict]]
    size: NotRequired[int]
