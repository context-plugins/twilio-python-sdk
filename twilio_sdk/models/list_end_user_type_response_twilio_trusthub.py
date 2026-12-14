from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta import Meta, MetaDict
from .trusthub_v1_end_user_type import TrusthubV1EndUserType, TrusthubV1EndUserTypeDict


class ListEndUserTypeResponseTwilioTrusthub(SdkBaseModel):
    end_user_types: Optional[list[TrusthubV1EndUserType]] = UNSET
    meta: Optional[Meta] = UNSET


class ListEndUserTypeResponseTwilioTrusthubDict(TypedDict):
    end_user_types: NotRequired[list[TrusthubV1EndUserTypeDict]]
    meta: NotRequired[MetaDict]
