from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capture_rule_channel_settings import CaptureRuleChannelSettings, CaptureRuleChannelSettingsDict
from .status_timeouts_channel_settings import StatusTimeoutsChannelSettings, StatusTimeoutsChannelSettingsDict


class ChannelSettingsV2ControlPlaneConfigurationsRequest(SdkBaseModel):
    status_timeouts: Optional[StatusTimeoutsChannelSettings] = Field(default=UNSET, alias="statusTimeouts")
    capture_rules: Optional[list[CaptureRuleChannelSettings]] = Field(default=UNSET, alias="captureRules")


class ChannelSettingsV2ControlPlaneConfigurationsRequestDict(TypedDict):
    status_timeouts: NotRequired[StatusTimeoutsChannelSettingsDict]
    capture_rules: NotRequired[list[CaptureRuleChannelSettingsDict]]
