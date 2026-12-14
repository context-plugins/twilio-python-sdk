from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HostedNumberOrderEnumVerificationTypeTwilioNumbersPhonebill(str, Enum):
    PHONE_CALL = "phone-call"
    PHONE_BILL = "phone-bill"

    __str__ = str.__str__


HostedNumberOrderEnumVerificationTypeTwilioNumbersPhonebillOrStr: TypeAlias = Annotated[
    HostedNumberOrderEnumVerificationTypeTwilioNumbersPhonebill | str,
    open_enum_validator(HostedNumberOrderEnumVerificationTypeTwilioNumbersPhonebill),
]
