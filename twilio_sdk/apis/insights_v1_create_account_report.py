from __future__ import annotations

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
from ..models.insights_v2_create_account_report_request import (
    InsightsV2CreateAccountReportRequest,
    InsightsV2CreateAccountReportRequestDict,
)
from ..models.insights_v2_create_report_response import InsightsV2CreateReportResponse
from ..server.server import Server


class InsightsV1CreateAccountReport:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InsightsV1CreateAccountReportWithRawResponse(client, server, auth)

    def create_account_report(
        self,
        *,
        body: InsightsV2CreateAccountReportRequest | InsightsV2CreateAccountReportRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InsightsV2CreateReportResponse:
        """Create a Report for a specific account with given time range and filters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_account_report(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> InsightsV1CreateAccountReportWithRawResponse:
        return self._with_raw_response


class AsyncInsightsV1CreateAccountReport:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInsightsV1CreateAccountReportWithRawResponse(client, server, auth)

    async def create_account_report(
        self,
        *,
        body: InsightsV2CreateAccountReportRequest | InsightsV2CreateAccountReportRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InsightsV2CreateReportResponse:
        """Create a Report for a specific account with given time range and filters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_account_report(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncInsightsV1CreateAccountReportWithRawResponse:
        return self._with_raw_response


class InsightsV1CreateAccountReportWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_account_report(
        self,
        *,
        body: InsightsV2CreateAccountReportRequest | InsightsV2CreateAccountReportRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InsightsV2CreateReportResponse, RawError]:
        """Create a Report for a specific account with given time range and filters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_twilio_insights("/v2/Voice/Reports"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InsightsV2CreateAccountReportRequest | InsightsV2CreateAccountReportRequestDict | None](
                body
            ),
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[InsightsV2CreateReportResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncInsightsV1CreateAccountReportWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_account_report(
        self,
        *,
        body: InsightsV2CreateAccountReportRequest | InsightsV2CreateAccountReportRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InsightsV2CreateReportResponse, RawError]:
        """Create a Report for a specific account with given time range and filters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_twilio_insights("/v2/Voice/Reports"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InsightsV2CreateAccountReportRequest | InsightsV2CreateAccountReportRequestDict | None](
                body
            ),
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[InsightsV2CreateReportResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
