from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthenticatorAttachmentConfig(str, Enum):
    PLATFORM = "platform"
    CROSS_PLATFORM = "cross-platform"
    ANY = "any"

    __str__ = str.__str__


AuthenticatorAttachmentConfigOrStr: TypeAlias = Annotated[
    AuthenticatorAttachmentConfig | str, open_enum_validator(AuthenticatorAttachmentConfig)
]
