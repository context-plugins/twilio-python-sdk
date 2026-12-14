from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta import Meta, MetaDict
from .trusthub_v1_supporting_document import TrusthubV1SupportingDocument, TrusthubV1SupportingDocumentDict


class ListSupportingDocumentResponseTwilioTrusthub(SdkBaseModel):
    results: Optional[list[TrusthubV1SupportingDocument]] = UNSET
    meta: Optional[Meta] = UNSET


class ListSupportingDocumentResponseTwilioTrusthubDict(TypedDict):
    results: NotRequired[list[TrusthubV1SupportingDocumentDict]]
    meta: NotRequired[MetaDict]
