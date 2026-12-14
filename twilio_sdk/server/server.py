from __future__ import annotations

from dataclasses import dataclass

from ..core import UrlTemplate
from .server_config import ServerConfig


@dataclass(frozen=True, slots=True)
class Server:
    config: ServerConfig

    def default(self, path: str) -> UrlTemplate:
        return self.config.default.resolve(path)

    def default_twilio_messaging(self, path: str) -> UrlTemplate:
        return self.config.default_twilio_messaging.resolve(path)

    def default_twilio_content(self, path: str) -> UrlTemplate:
        return self.config.default_twilio_content.resolve(path)

    def default_twilio_verify(self, path: str) -> UrlTemplate:
        return self.config.default_twilio_verify.resolve(path)

    def default_twilio_lookups(self, path: str) -> UrlTemplate:
        return self.config.default_twilio_lookups.resolve(path)

    def default_twilio_numbers(self, path: str) -> UrlTemplate:
        return self.config.default_twilio_numbers.resolve(path)

    def default_twilio_video(self, path: str) -> UrlTemplate:
        return self.config.default_twilio_video.resolve(path)

    def default_twilio_conversations(self, path: str) -> UrlTemplate:
        return self.config.default_twilio_conversations.resolve(path)

    def default_twilio_taskrouter(self, path: str) -> UrlTemplate:
        return self.config.default_twilio_taskrouter.resolve(path)

    def default_twilio_trusthub(self, path: str) -> UrlTemplate:
        return self.config.default_twilio_trusthub.resolve(path)

    def default_twilio_proxy(self, path: str) -> UrlTemplate:
        return self.config.default_twilio_proxy.resolve(path)

    def default_twilio_studio(self, path: str) -> UrlTemplate:
        return self.config.default_twilio_studio.resolve(path)

    def default_twilio_sync(self, path: str) -> UrlTemplate:
        return self.config.default_twilio_sync.resolve(path)

    def default_twilio_flex(self, path: str) -> UrlTemplate:
        return self.config.default_twilio_flex.resolve(path)

    def default_twilio_insights(self, path: str) -> UrlTemplate:
        return self.config.default_twilio_insights.resolve(path)
