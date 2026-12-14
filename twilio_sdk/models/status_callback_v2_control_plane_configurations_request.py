from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .enums.method_status_callback_v2_control_plane_configurations_request import (
    MethodStatusCallbackV2ControlPlaneConfigurationsRequest,
    MethodStatusCallbackV2ControlPlaneConfigurationsRequestOrStr,
)


class StatusCallbackV2ControlPlaneConfigurationsRequest(SdkBaseModel):
    url: str
    method: (
        MethodStatusCallbackV2ControlPlaneConfigurationsRequestOrStr
    ) = MethodStatusCallbackV2ControlPlaneConfigurationsRequest.POST


class StatusCallbackV2ControlPlaneConfigurationsRequestDict(TypedDict):
    url: str
    method: NotRequired[MethodStatusCallbackV2ControlPlaneConfigurationsRequestOrStr]
