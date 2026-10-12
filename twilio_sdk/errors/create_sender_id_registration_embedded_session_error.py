from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.accounts_calls_recordings_sid_json201041408_error1 import AccountsCallsRecordingsSidJson201041408Error1

CreateSenderIdRegistrationEmbeddedSessionErrorBody: TypeAlias = AccountsCallsRecordingsSidJson201041408Error1 | RawError


@dataclass(frozen=True, slots=True)
class _CreateSenderIdRegistrationEmbeddedSessionError:
    def map(self, status_code: int, content: bytes) -> CreateSenderIdRegistrationEmbeddedSessionErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return decode_json[AccountsCallsRecordingsSidJson201041408Error1](content)
            case _:
                return RawError(status_code, content)


create_sender_id_registration_embedded_session_error_mapper: Final[
    ErrorMapper[CreateSenderIdRegistrationEmbeddedSessionErrorBody]
] = _CreateSenderIdRegistrationEmbeddedSessionError()
