from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta import Meta, MetaDict
from .studio_v2_flow_execution_execution_step import (
    StudioV2FlowExecutionExecutionStep,
    StudioV2FlowExecutionExecutionStepDict,
)


class ListExecutionStepResponseTwilioStudio(SdkBaseModel):
    steps: Optional[list[StudioV2FlowExecutionExecutionStep]] = UNSET
    meta: Optional[Meta] = UNSET


class ListExecutionStepResponseTwilioStudioDict(TypedDict):
    steps: NotRequired[list[StudioV2FlowExecutionExecutionStepDict]]
    meta: NotRequired[MetaDict]
