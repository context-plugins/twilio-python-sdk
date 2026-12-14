from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WorkerReservationEnumCallStatus(str, Enum):
    INITIATED = "initiated"
    RINGING = "ringing"
    ANSWERED = "answered"
    COMPLETED = "completed"

    __str__ = str.__str__


WorkerReservationEnumCallStatusOrStr: TypeAlias = Annotated[
    WorkerReservationEnumCallStatus | str, open_enum_validator(WorkerReservationEnumCallStatus)
]
