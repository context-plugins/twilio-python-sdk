from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class CallSummaryCrelayInterruptions(SdkBaseModel):
    customer_to_agent: int = 0
    agent_to_customer: int = 0


class CallSummaryCrelayInterruptionsDict(TypedDict):
    customer_to_agent: NotRequired[int]
    agent_to_customer: NotRequired[int]
