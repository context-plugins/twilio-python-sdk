from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_v2_conversations_request import (
    ConfigurationV2ConversationsRequest,
    ConfigurationV2ConversationsRequestDict,
)
from .participant import Participant, ParticipantDict


class V2ConversationsRequest(SdkBaseModel):
    configuration_id: str = Field(alias="configurationId")
    """The ID of an existing configuration."""

    name: Optional[str] = UNSET
    """The name of the conversation."""

    configuration: Optional[ConfigurationV2ConversationsRequest] = UNSET
    """Conversation configuration settings."""

    participants: Optional[list[Participant]] = UNSET
    """Optional list of Participants to create with the Conversation."""


class V2ConversationsRequestDict(TypedDict):
    configuration_id: str
    name: NotRequired[str]
    configuration: NotRequired[ConfigurationV2ConversationsRequestDict]
    participants: NotRequired[list[ParticipantDict]]
