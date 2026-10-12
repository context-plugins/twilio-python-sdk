from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.accounts_calls_recordings_sid_json201041408_error1 import AccountsCallsRecordingsSidJson201041408Error1

FetchConfiguration2ErrorBody: TypeAlias = AccountsCallsRecordingsSidJson201041408Error1 | RawError


@dataclass(frozen=True, slots=True)
class _FetchConfiguration2Error:
    def map(self, status_code: int, content: bytes) -> FetchConfiguration2ErrorBody:
        match status_code:
            case 404 | 429 | 500 | 503:
                return decode_json[AccountsCallsRecordingsSidJson201041408Error1](content)
            case _:
                return RawError(status_code, content)


fetch_configuration2_error_mapper: Final[ErrorMapper[FetchConfiguration2ErrorBody]] = _FetchConfiguration2Error()
