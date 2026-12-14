from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..models.numbers_v1_porting_webhook_configuration import NumbersV1PortingWebhookConfiguration
from ..server.server import Server


class NumbersV1PortingWebhookConfigurationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NumbersV1PortingWebhookConfigurationApiWithRawResponse(client, server, auth)

    def create_porting_webhook_configuration(
        self, *, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> NumbersV1PortingWebhookConfiguration:
        """Create a Webhook Configuration

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_porting_webhook_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> NumbersV1PortingWebhookConfigurationApiWithRawResponse:
        return self._with_raw_response


class AsyncNumbersV1PortingWebhookConfigurationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNumbersV1PortingWebhookConfigurationApiWithRawResponse(client, server, auth)

    async def create_porting_webhook_configuration(
        self, *, body: dict[str, Any] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> NumbersV1PortingWebhookConfiguration:
        """Create a Webhook Configuration

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_porting_webhook_configuration(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncNumbersV1PortingWebhookConfigurationApiWithRawResponse:
        return self._with_raw_response


class NumbersV1PortingWebhookConfigurationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_porting_webhook_configuration(
        self, *, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[NumbersV1PortingWebhookConfiguration, RawError]:
        """Create a Webhook Configuration

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_twilio_numbers("/v1/Porting/Configuration/Webhook"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any] | None](body),
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[NumbersV1PortingWebhookConfiguration],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncNumbersV1PortingWebhookConfigurationApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def create_porting_webhook_configuration(
        self, *, body: dict[str, Any] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[NumbersV1PortingWebhookConfiguration, RawError]:
        """Create a Webhook Configuration

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_twilio_numbers("/v1/Porting/Configuration/Webhook"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any] | None](body),
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[NumbersV1PortingWebhookConfiguration],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
