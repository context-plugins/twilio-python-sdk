from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .conversations_v2_participant import ConversationsV2Participant, ConversationsV2ParticipantDict
from .meta_with_optional_key import MetaWithOptionalKey, MetaWithOptionalKeyDict


class V2ConversationsParticipantsResponse(SdkBaseModel):
    participants: list[ConversationsV2Participant]
    meta: MetaWithOptionalKey


class V2ConversationsParticipantsResponseDict(TypedDict):
    participants: list[ConversationsV2ParticipantDict]
    meta: MetaWithOptionalKeyDict
