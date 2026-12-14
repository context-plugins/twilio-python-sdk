from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceConversationParticipantEnumWebhookEnabledType(str, Enum):
    TRUE = "true"
    FALSE = "false"

    __str__ = str.__str__


ServiceConversationParticipantEnumWebhookEnabledTypeOrStr: TypeAlias = Annotated[
    ServiceConversationParticipantEnumWebhookEnabledType | str,
    open_enum_validator(ServiceConversationParticipantEnumWebhookEnabledType),
]
