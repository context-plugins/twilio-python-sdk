from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta import Meta, MetaDict
from .trusthub_v1_end_user import TrusthubV1EndUser, TrusthubV1EndUserDict


class ListEndUserResponseTwilioTrusthub(SdkBaseModel):
    results: Optional[list[TrusthubV1EndUser]] = UNSET
    meta: Optional[Meta] = UNSET


class ListEndUserResponseTwilioTrusthubDict(TypedDict):
    results: NotRequired[list[TrusthubV1EndUserDict]]
    meta: NotRequired[MetaDict]
