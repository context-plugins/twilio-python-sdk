from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnnounceMethodUpdateParticipant(str, Enum):
    """The HTTP method we should use to call ``announce_url``. Can be: ``GET`` or ``POST`` and defaults to ``POST``."""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


AnnounceMethodUpdateParticipantOrStr: TypeAlias = Annotated[
    AnnounceMethodUpdateParticipant | str, open_enum_validator(AnnounceMethodUpdateParticipant)
]
