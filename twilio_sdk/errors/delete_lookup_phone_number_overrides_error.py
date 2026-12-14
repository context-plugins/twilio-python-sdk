from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v2_phone_numbers_overrides400_error_model import V2PhoneNumbersOverrides400ErrorModel

DeleteLookupPhoneNumberOverridesErrorBody: TypeAlias = V2PhoneNumbersOverrides400ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _DeleteLookupPhoneNumberOverridesError:
    def map(self, status_code: int, content: bytes) -> DeleteLookupPhoneNumberOverridesErrorBody:
        match status_code:
            case 400:
                return decode_json[V2PhoneNumbersOverrides400ErrorModel](content)
            case _:
                return RawError(status_code, content)


delete_lookup_phone_number_overrides_error_mapper: Final[
    ErrorMapper[DeleteLookupPhoneNumberOverridesErrorBody]
] = _DeleteLookupPhoneNumberOverridesError()
