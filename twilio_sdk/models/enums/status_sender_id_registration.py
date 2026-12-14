from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSenderIdRegistration(str, Enum):
    """Status of the Sender ID Registration Application"""

    DRAFT = "DRAFT"
    PENDING_REVIEW = "PENDING_REVIEW"
    IN_REVIEW = "IN_REVIEW"
    TWILIO_APPROVED = "TWILIO_APPROVED"
    TWILIO_REJECTED = "TWILIO_REJECTED"

    __str__ = str.__str__


StatusSenderIdRegistrationOrStr: TypeAlias = Annotated[
    StatusSenderIdRegistration | str, open_enum_validator(StatusSenderIdRegistration)
]
