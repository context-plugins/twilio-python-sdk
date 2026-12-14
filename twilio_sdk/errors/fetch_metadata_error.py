from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v3_insights_domains_conversations_metadata400_error_fetch_metadata import (
    V3InsightsDomainsConversationsMetadata400ErrorFetchMetadata,
)
from ..models.v3_insights_domains_conversations_metadata429_error_fetch_metadata import (
    V3InsightsDomainsConversationsMetadata429ErrorFetchMetadata,
)
from ..models.v3_insights_domains_conversations_metadata500_error_fetch_metadata import (
    V3InsightsDomainsConversationsMetadata500ErrorFetchMetadata,
)

FetchMetadataErrorBody: TypeAlias = (
    V3InsightsDomainsConversationsMetadata400ErrorFetchMetadata
    | V3InsightsDomainsConversationsMetadata429ErrorFetchMetadata
    | V3InsightsDomainsConversationsMetadata500ErrorFetchMetadata
    | RawError
)


@dataclass(frozen=True, slots=True)
class _FetchMetadataError:
    def map(self, status_code: int, content: bytes) -> FetchMetadataErrorBody:
        match status_code:
            case 400:
                return decode_json[V3InsightsDomainsConversationsMetadata400ErrorFetchMetadata](content)
            case 429:
                return decode_json[V3InsightsDomainsConversationsMetadata429ErrorFetchMetadata](content)
            case 500:
                return decode_json[V3InsightsDomainsConversationsMetadata500ErrorFetchMetadata](content)
            case _:
                return RawError(status_code, content)


fetch_metadata_error_mapper: Final[ErrorMapper[FetchMetadataErrorBody]] = _FetchMetadataError()
