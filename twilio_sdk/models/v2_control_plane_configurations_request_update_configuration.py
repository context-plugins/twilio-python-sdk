from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .channel_settings_v2_control_plane_configurations_request import (
    ChannelSettingsV2ControlPlaneConfigurationsRequest,
    ChannelSettingsV2ControlPlaneConfigurationsRequestDict,
)
from .enums.conversation_grouping_type_v2_control_plane_configurations_request import (
    ConversationGroupingTypeV2ControlPlaneConfigurationsRequestOrStr,
)
from .status_callback_v2_control_plane_configurations_request import (
    StatusCallbackV2ControlPlaneConfigurationsRequest,
    StatusCallbackV2ControlPlaneConfigurationsRequestDict,
)


class V2ControlPlaneConfigurationsRequestUpdateConfiguration(SdkBaseModel):
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """A human-readable name for the configuration. Limited to 32 characters."""

    description: str
    """Human-readable description for the configuration."""

    conversation_grouping_type: ConversationGroupingTypeV2ControlPlaneConfigurationsRequestOrStr = Field(
        alias="conversationGroupingType"
    )
    """The strategy Conversation Orchestrator uses to assign communications to conversations."""

    memory_store_id: str = Field(alias="memoryStoreId")
    """The Memory Store ID for profile resolution."""

    channel_settings: dict[str, ChannelSettingsV2ControlPlaneConfigurationsRequest] = Field(alias="channelSettings")
    status_callbacks: Optional[list[StatusCallbackV2ControlPlaneConfigurationsRequest]] = Field(
        default=UNSET, alias="statusCallbacks"
    )
    intelligence_configuration_ids: Optional[list[str]] = Field(default=UNSET, alias="intelligenceConfigurationIds")
    """A list of Conversational Intelligence configuration IDs."""

    memory_extraction_enabled: bool = Field(default=False, alias="memoryExtractionEnabled")
    """Whether memory extraction is enabled for conversations under this configuration. Defaults to false."""


class V2ControlPlaneConfigurationsRequestUpdateConfigurationDict(TypedDict):
    display_name: NotRequired[str]
    description: str
    conversation_grouping_type: ConversationGroupingTypeV2ControlPlaneConfigurationsRequestOrStr
    memory_store_id: str
    channel_settings: dict[str, ChannelSettingsV2ControlPlaneConfigurationsRequestDict]
    status_callbacks: NotRequired[list[StatusCallbackV2ControlPlaneConfigurationsRequestDict]]
    intelligence_configuration_ids: NotRequired[list[str]]
    memory_extraction_enabled: NotRequired[bool]
