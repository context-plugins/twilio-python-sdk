from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_v3_typing_indicator_error import (
    CreateV3TypingIndicatorErrorBody,
    create_v3_typing_indicator_error_mapper,
)
from ..models.unions.typing_indicator_request import TypingIndicatorRequest, TypingIndicatorRequestDict
from ..models.v3_indicators_typing_json_response import V3IndicatorsTypingJsonResponse
from ..server.server import Server


class MessagingV3TypingIndicator:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MessagingV3TypingIndicatorWithRawResponse(client, server, auth)

    def create_v3_typing_indicator(
        self,
        body: TypingIndicatorRequest | TypingIndicatorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V3IndicatorsTypingJsonResponse:
        """Send a typing indicator to notify the recipient that you are composing a message. Supported channels:
        WhatsApp, Apple Messages for Business. The request body varies by channel — use the ``channel`` field as the
        discriminator.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Typing indicator was successfully sent to the recipient.

        Raises:
            ApiError: Invalid request. The request body is missing required fields or contains invalid values.
                Authentication credentials are missing or invalid. The account is not authorized to send typing
                indicators for this channel. ``error`` is ``V3IndicatorsTypingJson400ErrorCreateV3TypingIndicator |
                V3IndicatorsTypingJson401ErrorCreateV3TypingIndicator |
                V3IndicatorsTypingJson403ErrorCreateV3TypingIndicator | RawError``."""
        return unwrap(self._with_raw_response.create_v3_typing_indicator(body, request_options=request_options))

    @property
    def with_raw_response(self) -> MessagingV3TypingIndicatorWithRawResponse:
        return self._with_raw_response


class AsyncMessagingV3TypingIndicator:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMessagingV3TypingIndicatorWithRawResponse(client, server, auth)

    async def create_v3_typing_indicator(
        self,
        body: TypingIndicatorRequest | TypingIndicatorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V3IndicatorsTypingJsonResponse:
        """Send a typing indicator to notify the recipient that you are composing a message. Supported channels:
        WhatsApp, Apple Messages for Business. The request body varies by channel — use the ``channel`` field as the
        discriminator.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Typing indicator was successfully sent to the recipient.

        Raises:
            ApiError: Invalid request. The request body is missing required fields or contains invalid values.
                Authentication credentials are missing or invalid. The account is not authorized to send typing
                indicators for this channel. ``error`` is ``V3IndicatorsTypingJson400ErrorCreateV3TypingIndicator |
                V3IndicatorsTypingJson401ErrorCreateV3TypingIndicator |
                V3IndicatorsTypingJson403ErrorCreateV3TypingIndicator | RawError``."""
        return unwrap(await self._with_raw_response.create_v3_typing_indicator(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMessagingV3TypingIndicatorWithRawResponse:
        return self._with_raw_response


class MessagingV3TypingIndicatorWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_v3_typing_indicator(
        self,
        body: TypingIndicatorRequest | TypingIndicatorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V3IndicatorsTypingJsonResponse, CreateV3TypingIndicatorErrorBody]:
        """Send a typing indicator to notify the recipient that you are composing a message. Supported channels:
        WhatsApp, Apple Messages for Business. The request body varies by channel — use the ``channel`` field as the
        discriminator.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_twilio_messaging("/v3/Indicators/Typing.json"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TypingIndicatorRequest | TypingIndicatorRequestDict](body),
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[V3IndicatorsTypingJsonResponse],
            error_mapper=create_v3_typing_indicator_error_mapper,
            request_options=request_options,
        )


class AsyncMessagingV3TypingIndicatorWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_v3_typing_indicator(
        self,
        body: TypingIndicatorRequest | TypingIndicatorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V3IndicatorsTypingJsonResponse, CreateV3TypingIndicatorErrorBody]:
        """Send a typing indicator to notify the recipient that you are composing a message. Supported channels:
        WhatsApp, Apple Messages for Business. The request body varies by channel — use the ``channel`` field as the
        discriminator.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_twilio_messaging("/v3/Indicators/Typing.json"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TypingIndicatorRequest | TypingIndicatorRequestDict](body),
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[V3IndicatorsTypingJsonResponse],
            error_mapper=create_v3_typing_indicator_error_mapper,
            request_options=request_options,
        )
