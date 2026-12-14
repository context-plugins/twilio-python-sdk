from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FlexMeetingCallbackEventsEnumWebhookMethod(str, Enum):
    """The Webhook Method of Global Webhook Configuration. One of ``POST`` or ``GET``."""

    POST = "POST"
    GET = "GET"

    __str__ = str.__str__


FlexMeetingCallbackEventsEnumWebhookMethodOrStr: TypeAlias = Annotated[
    FlexMeetingCallbackEventsEnumWebhookMethod | str, open_enum_validator(FlexMeetingCallbackEventsEnumWebhookMethod)
]
