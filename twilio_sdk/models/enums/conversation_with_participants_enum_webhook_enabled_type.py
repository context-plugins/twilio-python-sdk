from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConversationWithParticipantsEnumWebhookEnabledType(str, Enum):
    TRUE = "true"
    FALSE = "false"

    __str__ = str.__str__


ConversationWithParticipantsEnumWebhookEnabledTypeOrStr: TypeAlias = Annotated[
    ConversationWithParticipantsEnumWebhookEnabledType | str,
    open_enum_validator(ConversationWithParticipantsEnumWebhookEnabledType),
]
