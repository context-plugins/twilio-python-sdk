from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta import Meta, MetaDict
from .proxy_v1_service_session_participant import ProxyV1ServiceSessionParticipant, ProxyV1ServiceSessionParticipantDict


class ListParticipantResponseTwilioProxy(SdkBaseModel):
    participants: Optional[list[ProxyV1ServiceSessionParticipant]] = UNSET
    meta: Optional[Meta] = UNSET


class ListParticipantResponseTwilioProxyDict(TypedDict):
    participants: NotRequired[list[ProxyV1ServiceSessionParticipantDict]]
    meta: NotRequired[MetaDict]
