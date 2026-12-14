from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v2_services_verifications429_error_create_verification import (
    V2ServicesVerifications429ErrorCreateVerification,
)

CreateVerificationErrorBody: TypeAlias = V2ServicesVerifications429ErrorCreateVerification | RawError


@dataclass(frozen=True, slots=True)
class _CreateVerificationError:
    def map(self, status_code: int, content: bytes) -> CreateVerificationErrorBody:
        match status_code:
            case 429:
                return decode_json[V2ServicesVerifications429ErrorCreateVerification](content)
            case _:
                return RawError(status_code, content)


create_verification_error_mapper: Final[ErrorMapper[CreateVerificationErrorBody]] = _CreateVerificationError()
