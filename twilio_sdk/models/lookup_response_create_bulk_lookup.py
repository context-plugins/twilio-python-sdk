from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lookup_batch_response import LookupBatchResponse, LookupBatchResponseDict


class LookupResponseCreateBulkLookup(SdkBaseModel):
    phone_numbers: Optional[list[LookupBatchResponse]] = UNSET


class LookupResponseCreateBulkLookupDict(TypedDict):
    phone_numbers: NotRequired[list[LookupBatchResponseDict]]
