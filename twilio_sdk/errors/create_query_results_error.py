from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v3_insights_domains_conversations_query400_error_model import (
    V3InsightsDomainsConversationsQuery400ErrorModel,
)
from ..models.v3_insights_domains_conversations_query429_error_model import (
    V3InsightsDomainsConversationsQuery429ErrorModel,
)
from ..models.v3_insights_domains_conversations_query500_error_model import (
    V3InsightsDomainsConversationsQuery500ErrorModel,
)

CreateQueryResultsErrorBody: TypeAlias = (
    V3InsightsDomainsConversationsQuery400ErrorModel
    | V3InsightsDomainsConversationsQuery429ErrorModel
    | V3InsightsDomainsConversationsQuery500ErrorModel
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateQueryResultsError:
    def map(self, status_code: int, content: bytes) -> CreateQueryResultsErrorBody:
        match status_code:
            case 400:
                return decode_json[V3InsightsDomainsConversationsQuery400ErrorModel](content)
            case 429:
                return decode_json[V3InsightsDomainsConversationsQuery429ErrorModel](content)
            case 500:
                return decode_json[V3InsightsDomainsConversationsQuery500ErrorModel](content)
            case _:
                return RawError(status_code, content)


create_query_results_error_mapper: Final[ErrorMapper[CreateQueryResultsErrorBody]] = _CreateQueryResultsError()
