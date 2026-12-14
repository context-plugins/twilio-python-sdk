from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v2_phone_numbers_overrides400_error_model import V2PhoneNumbersOverrides400ErrorModel
from ..models.v2_phone_numbers_overrides404_error_model import V2PhoneNumbersOverrides404ErrorModel

UpdateLookupPhoneNumberOverridesErrorBody: TypeAlias = (
    V2PhoneNumbersOverrides400ErrorModel | V2PhoneNumbersOverrides404ErrorModel | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateLookupPhoneNumberOverridesError:
    def map(self, status_code: int, content: bytes) -> UpdateLookupPhoneNumberOverridesErrorBody:
        match status_code:
            case 400:
                return decode_json[V2PhoneNumbersOverrides400ErrorModel](content)
            case 404:
                return decode_json[V2PhoneNumbersOverrides404ErrorModel](content)
            case _:
                return RawError(status_code, content)


update_lookup_phone_number_overrides_error_mapper: Final[
    ErrorMapper[UpdateLookupPhoneNumberOverridesErrorBody]
] = _UpdateLookupPhoneNumberOverridesError()
