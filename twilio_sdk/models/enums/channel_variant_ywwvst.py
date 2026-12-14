from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelVariantYwwvst(str, Enum):
    VOICE = "VOICE"
    SMS = "SMS"
    RCS = "RCS"
    WHATSAPP = "WHATSAPP"
    CHAT = "CHAT"

    __str__ = str.__str__


ChannelVariantYwwvstOrStr: TypeAlias = Annotated[ChannelVariantYwwvst | str, open_enum_validator(ChannelVariantYwwvst)]
