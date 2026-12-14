from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConversationMessageEnumWebhookEnabledType(str, Enum):
    TRUE = "true"
    FALSE = "false"

    __str__ = str.__str__


ConversationMessageEnumWebhookEnabledTypeOrStr: TypeAlias = Annotated[
    ConversationMessageEnumWebhookEnabledType | str, open_enum_validator(ConversationMessageEnumWebhookEnabledType)
]
