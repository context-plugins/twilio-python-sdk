from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conversations_v1_service import ConversationsV1Service, ConversationsV1ServiceDict
from .meta import Meta, MetaDict


class ListServiceResponseTwilioConversations(SdkBaseModel):
    services: Optional[list[ConversationsV1Service]] = UNSET
    meta: Optional[Meta] = UNSET


class ListServiceResponseTwilioConversationsDict(TypedDict):
    services: NotRequired[list[ConversationsV1ServiceDict]]
    meta: NotRequired[MetaDict]
