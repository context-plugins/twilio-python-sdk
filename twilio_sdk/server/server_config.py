from __future__ import annotations

from typing import TypeAlias

from pydantic import BaseModel, ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UrlTemplate


class DefaultConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://api.twilio.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultTwilioMessagingConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://messaging.twilio.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultTwilioMessagingConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultTwilioContentConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://content.twilio.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultTwilioContentConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultTwilioVerifyConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://verify.twilio.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultTwilioVerifyConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultTwilioLookupsConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://lookups.twilio.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultTwilioLookupsConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultTwilioNumbersConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://numbers.twilio.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultTwilioNumbersConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultTwilioVideoConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://video.twilio.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultTwilioVideoConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultTwilioConversationsConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://conversations.twilio.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultTwilioConversationsConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultTwilioTaskrouterConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://taskrouter.twilio.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultTwilioTaskrouterConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultTwilioTrusthubConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://trusthub.twilio.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultTwilioTrusthubConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultTwilioProxyConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://proxy.twilio.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultTwilioProxyConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultTwilioStudioConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://studio.twilio.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultTwilioStudioConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultTwilioSyncConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://sync.twilio.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultTwilioSyncConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultTwilioFlexConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://flex-api.twilio.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultTwilioFlexConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultTwilioInsightsConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://insights.twilio.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultTwilioInsightsConfigDict(TypedDict):
    base_url: NotRequired[str]


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    default: DefaultConfig = Field(default_factory=DefaultConfig)
    default_twilio_messaging: DefaultTwilioMessagingConfig = Field(default_factory=DefaultTwilioMessagingConfig)
    default_twilio_content: DefaultTwilioContentConfig = Field(default_factory=DefaultTwilioContentConfig)
    default_twilio_verify: DefaultTwilioVerifyConfig = Field(default_factory=DefaultTwilioVerifyConfig)
    default_twilio_lookups: DefaultTwilioLookupsConfig = Field(default_factory=DefaultTwilioLookupsConfig)
    default_twilio_numbers: DefaultTwilioNumbersConfig = Field(default_factory=DefaultTwilioNumbersConfig)
    default_twilio_video: DefaultTwilioVideoConfig = Field(default_factory=DefaultTwilioVideoConfig)
    default_twilio_conversations: DefaultTwilioConversationsConfig = Field(
        default_factory=DefaultTwilioConversationsConfig
    )
    default_twilio_taskrouter: DefaultTwilioTaskrouterConfig = Field(default_factory=DefaultTwilioTaskrouterConfig)
    default_twilio_trusthub: DefaultTwilioTrusthubConfig = Field(default_factory=DefaultTwilioTrusthubConfig)
    default_twilio_proxy: DefaultTwilioProxyConfig = Field(default_factory=DefaultTwilioProxyConfig)
    default_twilio_studio: DefaultTwilioStudioConfig = Field(default_factory=DefaultTwilioStudioConfig)
    default_twilio_sync: DefaultTwilioSyncConfig = Field(default_factory=DefaultTwilioSyncConfig)
    default_twilio_flex: DefaultTwilioFlexConfig = Field(default_factory=DefaultTwilioFlexConfig)
    default_twilio_insights: DefaultTwilioInsightsConfig = Field(default_factory=DefaultTwilioInsightsConfig)

    @classmethod
    def coerce(cls, value: ServerConfigOrDict | None) -> ServerConfig:
        if isinstance(value, cls):
            return value
        return cls.model_validate(value if value is not None else {})


class ServerConfigDict(TypedDict):
    default: NotRequired[DefaultConfigDict]
    default_twilio_messaging: NotRequired[DefaultTwilioMessagingConfigDict]
    default_twilio_content: NotRequired[DefaultTwilioContentConfigDict]
    default_twilio_verify: NotRequired[DefaultTwilioVerifyConfigDict]
    default_twilio_lookups: NotRequired[DefaultTwilioLookupsConfigDict]
    default_twilio_numbers: NotRequired[DefaultTwilioNumbersConfigDict]
    default_twilio_video: NotRequired[DefaultTwilioVideoConfigDict]
    default_twilio_conversations: NotRequired[DefaultTwilioConversationsConfigDict]
    default_twilio_taskrouter: NotRequired[DefaultTwilioTaskrouterConfigDict]
    default_twilio_trusthub: NotRequired[DefaultTwilioTrusthubConfigDict]
    default_twilio_proxy: NotRequired[DefaultTwilioProxyConfigDict]
    default_twilio_studio: NotRequired[DefaultTwilioStudioConfigDict]
    default_twilio_sync: NotRequired[DefaultTwilioSyncConfigDict]
    default_twilio_flex: NotRequired[DefaultTwilioFlexConfigDict]
    default_twilio_insights: NotRequired[DefaultTwilioInsightsConfigDict]


ServerConfigOrDict: TypeAlias = ServerConfig | ServerConfigDict
