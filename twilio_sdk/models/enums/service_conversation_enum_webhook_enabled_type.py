from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceConversationEnumWebhookEnabledType(str, Enum):
    TRUE = "true"
    FALSE = "false"

    __str__ = str.__str__


ServiceConversationEnumWebhookEnabledTypeOrStr: TypeAlias = Annotated[
    ServiceConversationEnumWebhookEnabledType | str, open_enum_validator(ServiceConversationEnumWebhookEnabledType)
]
