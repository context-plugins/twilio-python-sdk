from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceConversationWithParticipantsEnumWebhookEnabledType(str, Enum):
    TRUE = "true"
    FALSE = "false"

    __str__ = str.__str__


ServiceConversationWithParticipantsEnumWebhookEnabledTypeOrStr: TypeAlias = Annotated[
    ServiceConversationWithParticipantsEnumWebhookEnabledType | str,
    open_enum_validator(ServiceConversationWithParticipantsEnumWebhookEnabledType),
]
