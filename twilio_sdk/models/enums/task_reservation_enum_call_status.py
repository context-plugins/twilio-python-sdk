from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskReservationEnumCallStatus(str, Enum):
    INITIATED = "initiated"
    RINGING = "ringing"
    ANSWERED = "answered"
    COMPLETED = "completed"

    __str__ = str.__str__


TaskReservationEnumCallStatusOrStr: TypeAlias = Annotated[
    TaskReservationEnumCallStatus | str, open_enum_validator(TaskReservationEnumCallStatus)
]
