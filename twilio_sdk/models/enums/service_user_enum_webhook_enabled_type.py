from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceUserEnumWebhookEnabledType(str, Enum):
    TRUE = "true"
    FALSE = "false"

    __str__ = str.__str__


ServiceUserEnumWebhookEnabledTypeOrStr: TypeAlias = Annotated[
    ServiceUserEnumWebhookEnabledType | str, open_enum_validator(ServiceUserEnumWebhookEnabledType)
]
