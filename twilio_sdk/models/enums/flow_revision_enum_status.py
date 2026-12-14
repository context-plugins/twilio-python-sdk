from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FlowRevisionEnumStatus(str, Enum):
    """The status of the Flow. Can be: ``draft`` or ``published``."""

    DRAFT = "draft"
    PUBLISHED = "published"

    __str__ = str.__str__


FlowRevisionEnumStatusOrStr: TypeAlias = Annotated[
    FlowRevisionEnumStatus | str, open_enum_validator(FlowRevisionEnumStatus)
]
