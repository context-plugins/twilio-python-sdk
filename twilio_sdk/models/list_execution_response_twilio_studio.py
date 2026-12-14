from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta import Meta, MetaDict
from .studio_v2_flow_execution import StudioV2FlowExecution, StudioV2FlowExecutionDict


class ListExecutionResponseTwilioStudio(SdkBaseModel):
    executions: Optional[list[StudioV2FlowExecution]] = UNSET
    meta: Optional[Meta] = UNSET


class ListExecutionResponseTwilioStudioDict(TypedDict):
    executions: NotRequired[list[StudioV2FlowExecutionDict]]
    meta: NotRequired[MetaDict]
