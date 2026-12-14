from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTwilioFlex(str, Enum):
    UNKNOWN = "unknown"
    CREATION_IN_PROGRESS = "creation-in-progress"
    READY = "ready"
    CREATION_FAILED = "creation-failed"
    DELETION_IN_PROGRESS = "deletion-in-progress"
    DELETED = "deleted"
    DELETION_FAILED = "deletion-failed"

    __str__ = str.__str__


StatusTwilioFlexOrStr: TypeAlias = Annotated[StatusTwilioFlex | str, open_enum_validator(StatusTwilioFlex)]
