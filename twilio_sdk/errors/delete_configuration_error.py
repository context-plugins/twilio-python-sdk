from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.accounts_calls_recordings_sid_json201041408_error1 import AccountsCallsRecordingsSidJson201041408Error1

DeleteConfigurationErrorBody: TypeAlias = AccountsCallsRecordingsSidJson201041408Error1 | RawError


@dataclass(frozen=True, slots=True)
class _DeleteConfigurationError:
    def map(self, status_code: int, content: bytes) -> DeleteConfigurationErrorBody:
        match status_code:
            case 404 | 409 | 429 | 500 | 503:
                return decode_json[AccountsCallsRecordingsSidJson201041408Error1](content)
            case _:
                return RawError(status_code, content)


delete_configuration_error_mapper: Final[ErrorMapper[DeleteConfigurationErrorBody]] = _DeleteConfigurationError()
