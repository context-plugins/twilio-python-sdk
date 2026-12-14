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
from ..models.numbers_v1_bulk_eligibility import NumbersV1BulkEligibility
from ..server.server import Server


class NumbersV1BulkEligibilityApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NumbersV1BulkEligibilityApiWithRawResponse(client, server, auth)

    def create_bulk_eligibility(
        self, *, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> NumbersV1BulkEligibility:
        """Create a bulk eligibility check for a set of numbers that you want to host in Twilio.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_bulk_eligibility(body=body, request_options=request_options))

    def fetch_bulk_eligibility(
        self, request_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> NumbersV1BulkEligibility:
        """Fetch an eligibility bulk check that you requested to host in Twilio.

        Args:
            request_id: The SID of the bulk eligibility check that you want to know about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.fetch_bulk_eligibility(request_id, request_options=request_options))

    @property
    def with_raw_response(self) -> NumbersV1BulkEligibilityApiWithRawResponse:
        return self._with_raw_response


class AsyncNumbersV1BulkEligibilityApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNumbersV1BulkEligibilityApiWithRawResponse(client, server, auth)

    async def create_bulk_eligibility(
        self, *, body: dict[str, Any] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> NumbersV1BulkEligibility:
        """Create a bulk eligibility check for a set of numbers that you want to host in Twilio.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_bulk_eligibility(body=body, request_options=request_options))

    async def fetch_bulk_eligibility(
        self, request_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> NumbersV1BulkEligibility:
        """Fetch an eligibility bulk check that you requested to host in Twilio.

        Args:
            request_id: The SID of the bulk eligibility check that you want to know about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.fetch_bulk_eligibility(request_id, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncNumbersV1BulkEligibilityApiWithRawResponse:
        return self._with_raw_response


class NumbersV1BulkEligibilityApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_bulk_eligibility(
        self, *, body: dict[str, Any] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[NumbersV1BulkEligibility, RawError]:
        """Create a bulk eligibility check for a set of numbers that you want to host in Twilio.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_twilio_numbers("/v1/HostedNumber/Eligibility/Bulk"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any] | None](body),
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[NumbersV1BulkEligibility],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def fetch_bulk_eligibility(
        self, request_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[NumbersV1BulkEligibility, RawError]:
        """Fetch an eligibility bulk check that you requested to host in Twilio.

        Args:
            request_id: The SID of the bulk eligibility check that you want to know about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_numbers("/v1/HostedNumber/Eligibility/Bulk/{RequestId}"),
            path_params=[param[str]("RequestId", request_id)],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[NumbersV1BulkEligibility],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncNumbersV1BulkEligibilityApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_bulk_eligibility(
        self, *, body: dict[str, Any] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[NumbersV1BulkEligibility, RawError]:
        """Create a bulk eligibility check for a set of numbers that you want to host in Twilio.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_twilio_numbers("/v1/HostedNumber/Eligibility/Bulk"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any] | None](body),
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[NumbersV1BulkEligibility],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def fetch_bulk_eligibility(
        self, request_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[NumbersV1BulkEligibility, RawError]:
        """Fetch an eligibility bulk check that you requested to host in Twilio.

        Args:
            request_id: The SID of the bulk eligibility check that you want to know about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_numbers("/v1/HostedNumber/Eligibility/Bulk/{RequestId}"),
            path_params=[param[str]("RequestId", request_id)],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[NumbersV1BulkEligibility],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
