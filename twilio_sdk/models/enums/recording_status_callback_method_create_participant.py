from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecordingStatusCallbackMethodCreateParticipant(str, Enum):
    """The HTTP method we should use when we call ``recording_status_callback``. Can be: ``GET`` or ``POST`` and
    defaults to ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


RecordingStatusCallbackMethodCreateParticipantOrStr: TypeAlias = Annotated[
    RecordingStatusCallbackMethodCreateParticipant | str,
    open_enum_validator(RecordingStatusCallbackMethodCreateParticipant),
]
