from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v2_rate_limits_fields_bucket400_error_model import V2RateLimitsFieldsBucket400ErrorModel

UpdateLookupRateLimitErrorBody: TypeAlias = V2RateLimitsFieldsBucket400ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _UpdateLookupRateLimitError:
    def map(self, status_code: int, content: bytes) -> UpdateLookupRateLimitErrorBody:
        match status_code:
            case 400:
                return decode_json[V2RateLimitsFieldsBucket400ErrorModel](content)
            case _:
                return RawError(status_code, content)


update_lookup_rate_limit_error_mapper: Final[
    ErrorMapper[UpdateLookupRateLimitErrorBody]
] = _UpdateLookupRateLimitError()
