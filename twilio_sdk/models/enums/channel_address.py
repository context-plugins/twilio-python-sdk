from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelAddress(str, Enum):
    VOICE = "VOICE"
    SMS = "SMS"
    RCS = "RCS"
    EMAIL = "EMAIL"
    WHATSAPP = "WHATSAPP"
    CHAT = "CHAT"
    API = "API"
    SYSTEM = "SYSTEM"

    __str__ = str.__str__


ChannelAddressOrStr: TypeAlias = Annotated[ChannelAddress | str, open_enum_validator(ChannelAddress)]
