from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizationDocumentEnumStatus(str, Enum):
    """The status of the authorization document. Can be: ``opened``, ``signing``, ``signed``, ``canceled``, or
    ``failed``."""

    OPENED = "opened"
    SIGNING = "signing"
    SIGNED = "signed"
    CANCELED = "canceled"
    FAILED = "failed"

    __str__ = str.__str__


AuthorizationDocumentEnumStatusOrStr: TypeAlias = Annotated[
    AuthorizationDocumentEnumStatus | str, open_enum_validator(AuthorizationDocumentEnumStatus)
]
