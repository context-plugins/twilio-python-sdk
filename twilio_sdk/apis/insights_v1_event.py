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
from ..models.enums.event_enum_twilio_edge import EventEnumTwilioEdgeOrStr
from ..models.list_event_response_twilio_insights import ListEventResponseTwilioInsights
from ..server.server import Server


class InsightsV1Event:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InsightsV1EventWithRawResponse(client, server, auth)

    def list_event2(
        self,
        call_sid: str,
        *,
        edge: EventEnumTwilioEdgeOrStr | None = None,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEventResponseTwilioInsights:
        """Get a list of Call Insight Events for a Call.

        Args:
            call_sid: The unique SID identifier of the Call.
            edge: The Edge of this Event. One of ``unknown_edge``, ``carrier_edge``, ``sip_edge``, ``sdk_edge`` or
                ``client_edge``.
            page_size: How many resources to return in each list page. The default is 50, and the maximum is 1000.
            page: The page index. This value is simply for client state.
            page_token: The page token. This is provided by the API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_event2(
                call_sid,
                edge=edge,
                page_size=page_size,
                page=page,
                page_token=page_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> InsightsV1EventWithRawResponse:
        return self._with_raw_response


class AsyncInsightsV1Event:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInsightsV1EventWithRawResponse(client, server, auth)

    async def list_event2(
        self,
        call_sid: str,
        *,
        edge: EventEnumTwilioEdgeOrStr | None = None,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEventResponseTwilioInsights:
        """Get a list of Call Insight Events for a Call.

        Args:
            call_sid: The unique SID identifier of the Call.
            edge: The Edge of this Event. One of ``unknown_edge``, ``carrier_edge``, ``sip_edge``, ``sdk_edge`` or
                ``client_edge``.
            page_size: How many resources to return in each list page. The default is 50, and the maximum is 1000.
            page: The page index. This value is simply for client state.
            page_token: The page token. This is provided by the API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_event2(
                call_sid,
                edge=edge,
                page_size=page_size,
                page=page,
                page_token=page_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncInsightsV1EventWithRawResponse:
        return self._with_raw_response


class InsightsV1EventWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_event2(
        self,
        call_sid: str,
        *,
        edge: EventEnumTwilioEdgeOrStr | None = None,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEventResponseTwilioInsights, RawError]:
        """Get a list of Call Insight Events for a Call.

        Args:
            call_sid: The unique SID identifier of the Call.
            edge: The Edge of this Event. One of ``unknown_edge``, ``carrier_edge``, ``sip_edge``, ``sdk_edge`` or
                ``client_edge``.
            page_size: How many resources to return in each list page. The default is 50, and the maximum is 1000.
            page: The page index. This value is simply for client state.
            page_token: The page token. This is provided by the API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_insights("/v1/Voice/{CallSid}/Events"),
            path_params=[param[str]("CallSid", call_sid)],
            query_params=[
                param[EventEnumTwilioEdgeOrStr | None]("Edge", edge),
                param[int | None]("PageSize", page_size),
                param[int | None]("Page", page),
                param[str | None]("PageToken", page_token),
            ],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[ListEventResponseTwilioInsights],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncInsightsV1EventWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_event2(
        self,
        call_sid: str,
        *,
        edge: EventEnumTwilioEdgeOrStr | None = None,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEventResponseTwilioInsights, RawError]:
        """Get a list of Call Insight Events for a Call.

        Args:
            call_sid: The unique SID identifier of the Call.
            edge: The Edge of this Event. One of ``unknown_edge``, ``carrier_edge``, ``sip_edge``, ``sdk_edge`` or
                ``client_edge``.
            page_size: How many resources to return in each list page. The default is 50, and the maximum is 1000.
            page: The page index. This value is simply for client state.
            page_token: The page token. This is provided by the API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_insights("/v1/Voice/{CallSid}/Events"),
            path_params=[param[str]("CallSid", call_sid)],
            query_params=[
                param[EventEnumTwilioEdgeOrStr | None]("Edge", edge),
                param[int | None]("PageSize", page_size),
                param[int | None]("Page", page),
                param[str | None]("PageToken", page_token),
            ],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[ListEventResponseTwilioInsights],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
