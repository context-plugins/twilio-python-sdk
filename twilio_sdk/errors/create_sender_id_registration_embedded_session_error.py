from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v1_sender_id_registrations_embedded_sessions400_error_create_sender_id_registration_embedded_session import (
    V1SenderIdRegistrationsEmbeddedSessions400ErrorCreateSenderIdRegistrationEmbeddedSession,
)
from ..models.v1_sender_id_registrations_embedded_sessions404_error_create_sender_id_registration_embedded_session import (
    V1SenderIdRegistrationsEmbeddedSessions404ErrorCreateSenderIdRegistrationEmbeddedSession,
)
from ..models.v1_sender_id_registrations_embedded_sessions409_error_create_sender_id_registration_embedded_session import (
    V1SenderIdRegistrationsEmbeddedSessions409ErrorCreateSenderIdRegistrationEmbeddedSession,
)
from ..models.v1_sender_id_registrations_embedded_sessions500_error_create_sender_id_registration_embedded_session import (
    V1SenderIdRegistrationsEmbeddedSessions500ErrorCreateSenderIdRegistrationEmbeddedSession,
)

CreateSenderIdRegistrationEmbeddedSessionErrorBody: TypeAlias = (
    V1SenderIdRegistrationsEmbeddedSessions400ErrorCreateSenderIdRegistrationEmbeddedSession
    | V1SenderIdRegistrationsEmbeddedSessions404ErrorCreateSenderIdRegistrationEmbeddedSession
    | V1SenderIdRegistrationsEmbeddedSessions409ErrorCreateSenderIdRegistrationEmbeddedSession
    | V1SenderIdRegistrationsEmbeddedSessions500ErrorCreateSenderIdRegistrationEmbeddedSession
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateSenderIdRegistrationEmbeddedSessionError:
    def map(self, status_code: int, content: bytes) -> CreateSenderIdRegistrationEmbeddedSessionErrorBody:
        match status_code:
            case 400:
                return decode_json[
                    V1SenderIdRegistrationsEmbeddedSessions400ErrorCreateSenderIdRegistrationEmbeddedSession
                ](content)
            case 404:
                return decode_json[
                    V1SenderIdRegistrationsEmbeddedSessions404ErrorCreateSenderIdRegistrationEmbeddedSession
                ](content)
            case 409:
                return decode_json[
                    V1SenderIdRegistrationsEmbeddedSessions409ErrorCreateSenderIdRegistrationEmbeddedSession
                ](content)
            case 500:
                return decode_json[
                    V1SenderIdRegistrationsEmbeddedSessions500ErrorCreateSenderIdRegistrationEmbeddedSession
                ](content)
            case _:
                return RawError(status_code, content)


create_sender_id_registration_embedded_session_error_mapper: Final[
    ErrorMapper[CreateSenderIdRegistrationEmbeddedSessionErrorBody]
] = _CreateSenderIdRegistrationEmbeddedSessionError()
