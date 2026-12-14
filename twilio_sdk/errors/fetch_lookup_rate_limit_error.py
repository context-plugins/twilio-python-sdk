from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v2_rate_limits_fields_bucket400_error_model import V2RateLimitsFieldsBucket400ErrorModel
from ..models.v2_rate_limits_fields_bucket404_error_fetch_lookup_rate_limit import (
    V2RateLimitsFieldsBucket404ErrorFetchLookupRateLimit,
)

FetchLookupRateLimitErrorBody: TypeAlias = (
    V2RateLimitsFieldsBucket400ErrorModel | V2RateLimitsFieldsBucket404ErrorFetchLookupRateLimit | RawError
)


@dataclass(frozen=True, slots=True)
class _FetchLookupRateLimitError:
    def map(self, status_code: int, content: bytes) -> FetchLookupRateLimitErrorBody:
        match status_code:
            case 400:
                return decode_json[V2RateLimitsFieldsBucket400ErrorModel](content)
            case 404:
                return decode_json[V2RateLimitsFieldsBucket404ErrorFetchLookupRateLimit](content)
            case _:
                return RawError(status_code, content)


fetch_lookup_rate_limit_error_mapper: Final[ErrorMapper[FetchLookupRateLimitErrorBody]] = _FetchLookupRateLimitError()
