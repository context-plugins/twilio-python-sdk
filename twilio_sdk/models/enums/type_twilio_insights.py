from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeTwilioInsights(str, Enum):
    """Type of interruption event."""

    DTMF = "DTMF"
    SPEECH = "SPEECH"

    __str__ = str.__str__


TypeTwilioInsightsOrStr: TypeAlias = Annotated[TypeTwilioInsights | str, open_enum_validator(TypeTwilioInsights)]
