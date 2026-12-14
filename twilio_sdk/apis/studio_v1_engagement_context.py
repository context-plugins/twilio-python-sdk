from __future__ import annotations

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
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..models.studio_v1_flow_engagement_engagement_context import StudioV1FlowEngagementEngagementContext
from ..server.server import Server


class StudioV1EngagementContext:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StudioV1EngagementContextWithRawResponse(client, server, auth)

    def fetch_engagement_context(
        self, flow_sid: str, engagement_sid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StudioV1FlowEngagementEngagementContext:
        """Retrieve the most recent context for an Engagement.

        Args:
            flow_sid: The SID of the Flow.
            engagement_sid: The SID of the Engagement.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.fetch_engagement_context(flow_sid, engagement_sid, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> StudioV1EngagementContextWithRawResponse:
        return self._with_raw_response


class AsyncStudioV1EngagementContext:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStudioV1EngagementContextWithRawResponse(client, server, auth)

    async def fetch_engagement_context(
        self, flow_sid: str, engagement_sid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StudioV1FlowEngagementEngagementContext:
        """Retrieve the most recent context for an Engagement.

        Args:
            flow_sid: The SID of the Flow.
            engagement_sid: The SID of the Engagement.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.fetch_engagement_context(
                flow_sid, engagement_sid, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStudioV1EngagementContextWithRawResponse:
        return self._with_raw_response


class StudioV1EngagementContextWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def fetch_engagement_context(
        self, flow_sid: str, engagement_sid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StudioV1FlowEngagementEngagementContext, RawError]:
        """Retrieve the most recent context for an Engagement.

        Args:
            flow_sid: The SID of the Flow.
            engagement_sid: The SID of the Engagement.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_studio("/v1/Flows/{FlowSid}/Engagements/{EngagementSid}/Context"),
            path_params=[param[str]("FlowSid", flow_sid), param[str]("EngagementSid", engagement_sid)],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[StudioV1FlowEngagementEngagementContext],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncStudioV1EngagementContextWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def fetch_engagement_context(
        self, flow_sid: str, engagement_sid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StudioV1FlowEngagementEngagementContext, RawError]:
        """Retrieve the most recent context for an Engagement.

        Args:
            flow_sid: The SID of the Flow.
            engagement_sid: The SID of the Engagement.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_studio("/v1/Flows/{FlowSid}/Engagements/{EngagementSid}/Context"),
            path_params=[param[str]("FlowSid", flow_sid), param[str]("EngagementSid", engagement_sid)],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[StudioV1FlowEngagementEngagementContext],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
