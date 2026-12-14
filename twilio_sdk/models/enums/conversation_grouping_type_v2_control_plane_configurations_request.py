from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConversationGroupingTypeV2ControlPlaneConfigurationsRequest(str, Enum):
    """The strategy Conversation Orchestrator uses to assign communications to conversations."""

    GROUP_BY_PROFILE = "GROUP_BY_PROFILE"
    GROUP_BY_PARTICIPANT_ADDRESSES = "GROUP_BY_PARTICIPANT_ADDRESSES"
    GROUP_BY_PARTICIPANT_ADDRESSES_AND_CHANNEL_TYPE = "GROUP_BY_PARTICIPANT_ADDRESSES_AND_CHANNEL_TYPE"

    __str__ = str.__str__


ConversationGroupingTypeV2ControlPlaneConfigurationsRequestOrStr: TypeAlias = Annotated[
    ConversationGroupingTypeV2ControlPlaneConfigurationsRequest | str,
    open_enum_validator(ConversationGroupingTypeV2ControlPlaneConfigurationsRequest),
]
