from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserEnumWebhookEnabledType(str, Enum):
    TRUE = "true"
    FALSE = "false"

    __str__ = str.__str__


UserEnumWebhookEnabledTypeOrStr: TypeAlias = Annotated[
    UserEnumWebhookEnabledType | str, open_enum_validator(UserEnumWebhookEnabledType)
]
