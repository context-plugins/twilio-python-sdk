from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoomEnumRoomStatus(str, Enum):
    IN_PROGRESS = "in-progress"
    COMPLETED = "completed"
    FAILED = "failed"

    __str__ = str.__str__


RoomEnumRoomStatusOrStr: TypeAlias = Annotated[RoomEnumRoomStatus | str, open_enum_validator(RoomEnumRoomStatus)]
