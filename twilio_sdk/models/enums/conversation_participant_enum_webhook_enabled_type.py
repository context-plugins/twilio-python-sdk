from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConversationParticipantEnumWebhookEnabledType(str, Enum):
    TRUE = "true"
    FALSE = "false"

    __str__ = str.__str__


ConversationParticipantEnumWebhookEnabledTypeOrStr: TypeAlias = Annotated[
    ConversationParticipantEnumWebhookEnabledType | str,
    open_enum_validator(ConversationParticipantEnumWebhookEnabledType),
]
