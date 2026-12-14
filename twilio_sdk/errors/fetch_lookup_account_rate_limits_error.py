from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v2_rate_limits400_error_fetch_lookup_account_rate_limits import (
    V2RateLimits400ErrorFetchLookupAccountRateLimits,
)

FetchLookupAccountRateLimitsErrorBody: TypeAlias = V2RateLimits400ErrorFetchLookupAccountRateLimits | RawError


@dataclass(frozen=True, slots=True)
class _FetchLookupAccountRateLimitsError:
    def map(self, status_code: int, content: bytes) -> FetchLookupAccountRateLimitsErrorBody:
        match status_code:
            case 400:
                return decode_json[V2RateLimits400ErrorFetchLookupAccountRateLimits](content)
            case _:
                return RawError(status_code, content)


fetch_lookup_account_rate_limits_error_mapper: Final[
    ErrorMapper[FetchLookupAccountRateLimitsErrorBody]
] = _FetchLookupAccountRateLimitsError()
