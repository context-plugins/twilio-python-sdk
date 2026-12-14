from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VoiceMethodUpdateSipDomain(str, Enum):
    """The HTTP method we should use to call ``voice_url``"""

    GET = "GET"
    POST = "POST"

    __str__ = str.__str__


VoiceMethodUpdateSipDomainOrStr: TypeAlias = Annotated[
    VoiceMethodUpdateSipDomain | str, open_enum_validator(VoiceMethodUpdateSipDomain)
]
