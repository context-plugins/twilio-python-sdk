from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.accounts_calls_recordings_sid_json201041408_error1 import AccountsCallsRecordingsSidJson201041408Error1

UpdateCallRecordingErrorBody: TypeAlias = AccountsCallsRecordingsSidJson201041408Error1 | RawError


@dataclass(frozen=True, slots=True)
class _UpdateCallRecordingError:
    def map(self, status_code: int, content: bytes) -> UpdateCallRecordingErrorBody:
        match status_code:
            case 408:
                return decode_json[AccountsCallsRecordingsSidJson201041408Error1](content)
            case _:
                return RawError(status_code, content)


update_call_recording_error_mapper: Final[ErrorMapper[UpdateCallRecordingErrorBody]] = _UpdateCallRecordingError()
