from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address_conversation_orchestrator import AddressConversationOrchestrator, AddressConversationOrchestratorDict
from .enums.type_participant import TypeParticipantOrStr


class Participant(SdkBaseModel):
    name: Optional[str] = UNSET
    """Display name for the Participant."""

    type_: Optional[TypeParticipantOrStr] = Field(default=UNSET, alias="type")
    """Type of Participant in the Conversation."""

    profile_id: Optional[str] = Field(default=UNSET, alias="profileId")
    """Resolved profile ID."""

    addresses: Optional[list[AddressConversationOrchestrator]] = UNSET
    """List of Communication addresses for the Participant."""


class ParticipantDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[TypeParticipantOrStr]
    profile_id: NotRequired[str]
    addresses: NotRequired[list[AddressConversationOrchestratorDict]]
