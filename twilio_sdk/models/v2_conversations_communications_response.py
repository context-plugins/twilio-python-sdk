from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .conversations_v2_communication import ConversationsV2Communication, ConversationsV2CommunicationDict
from .meta_with_optional_key import MetaWithOptionalKey, MetaWithOptionalKeyDict


class V2ConversationsCommunicationsResponse(SdkBaseModel):
    communications: list[ConversationsV2Communication]
    meta: MetaWithOptionalKey


class V2ConversationsCommunicationsResponseDict(TypedDict):
    communications: list[ConversationsV2CommunicationDict]
    meta: MetaWithOptionalKeyDict
