from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelVariantTyikiu(str, Enum):
    """Channel type for the Participant address."""

    VOICE = "VOICE"
    SMS = "SMS"
    RCS = "RCS"
    WHATSAPP = "WHATSAPP"
    CHAT = "CHAT"

    __str__ = str.__str__


ChannelVariantTyikiuOrStr: TypeAlias = Annotated[ChannelVariantTyikiu | str, open_enum_validator(ChannelVariantTyikiu)]
