from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta import Meta, MetaDict
from .trusthub_v1_supporting_document_type import TrusthubV1SupportingDocumentType, TrusthubV1SupportingDocumentTypeDict


class ListSupportingDocumentTypeResponseTwilioTrusthub(SdkBaseModel):
    supporting_document_types: Optional[list[TrusthubV1SupportingDocumentType]] = UNSET
    meta: Optional[Meta] = UNSET


class ListSupportingDocumentTypeResponseTwilioTrusthubDict(TypedDict):
    supporting_document_types: NotRequired[list[TrusthubV1SupportingDocumentTypeDict]]
    meta: NotRequired[MetaDict]
