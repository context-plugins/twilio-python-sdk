from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VerificationAttemptEnumCallStatus(str, Enum):
    QUEUED = "queued"
    IN_PROGRESS = "in-progress"
    COMPLETED = "completed"
    BUSY = "busy"
    FAILED = "failed"
    NO_ANSWER = "no-answer"
    RINGING = "ringing"
    CANCELED = "canceled"

    __str__ = str.__str__


VerificationAttemptEnumCallStatusOrStr: TypeAlias = Annotated[
    VerificationAttemptEnumCallStatus | str, open_enum_validator(VerificationAttemptEnumCallStatus)
]
