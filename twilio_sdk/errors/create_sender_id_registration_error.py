from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v1_sender_id_registrations400_error_create_sender_id_registration import (
    V1SenderIdRegistrations400ErrorCreateSenderIdRegistration,
)
from ..models.v1_sender_id_registrations500_error_create_sender_id_registration import (
    V1SenderIdRegistrations500ErrorCreateSenderIdRegistration,
)

CreateSenderIdRegistrationErrorBody: TypeAlias = (
    V1SenderIdRegistrations400ErrorCreateSenderIdRegistration
    | V1SenderIdRegistrations500ErrorCreateSenderIdRegistration
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateSenderIdRegistrationError:
    def map(self, status_code: int, content: bytes) -> CreateSenderIdRegistrationErrorBody:
        match status_code:
            case 400:
                return decode_json[V1SenderIdRegistrations400ErrorCreateSenderIdRegistration](content)
            case 500:
                return decode_json[V1SenderIdRegistrations500ErrorCreateSenderIdRegistration](content)
            case _:
                return RawError(status_code, content)


create_sender_id_registration_error_mapper: Final[
    ErrorMapper[CreateSenderIdRegistrationErrorBody]
] = _CreateSenderIdRegistrationError()
