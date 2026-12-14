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
    form_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..models.studio_v2_flow_test_user import StudioV2FlowTestUser
from ..server.server import Server


class StudioV2FlowTestUserApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StudioV2FlowTestUserApiWithRawResponse(client, server, auth)

    def fetch_test_user(self, sid: str, *, request_options: RequestOptionsOrDict | None = None) -> StudioV2FlowTestUser:
        """Fetch flow test users

        Args:
            sid: Unique identifier of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.fetch_test_user(sid, request_options=request_options))

    def update_test_user(
        self, sid: str, test_users: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> StudioV2FlowTestUser:
        """Update flow test users

        Args:
            sid: Unique identifier of the flow.
            test_users: List of test user identities that can test draft versions of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_test_user(sid, test_users, request_options=request_options))

    @property
    def with_raw_response(self) -> StudioV2FlowTestUserApiWithRawResponse:
        return self._with_raw_response


class AsyncStudioV2FlowTestUserApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStudioV2FlowTestUserApiWithRawResponse(client, server, auth)

    async def fetch_test_user(
        self, sid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StudioV2FlowTestUser:
        """Fetch flow test users

        Args:
            sid: Unique identifier of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.fetch_test_user(sid, request_options=request_options))

    async def update_test_user(
        self, sid: str, test_users: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StudioV2FlowTestUser:
        """Update flow test users

        Args:
            sid: Unique identifier of the flow.
            test_users: List of test user identities that can test draft versions of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_test_user(sid, test_users, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncStudioV2FlowTestUserApiWithRawResponse:
        return self._with_raw_response


class StudioV2FlowTestUserApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def fetch_test_user(
        self, sid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StudioV2FlowTestUser, RawError]:
        """Fetch flow test users

        Args:
            sid: Unique identifier of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_studio("/v2/Flows/{Sid}/TestUsers"),
            path_params=[param[str]("Sid", sid)],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[StudioV2FlowTestUser],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_test_user(
        self, sid: str, test_users: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StudioV2FlowTestUser, RawError]:
        """Update flow test users

        Args:
            sid: Unique identifier of the flow.
            test_users: List of test user identities that can test draft versions of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_twilio_studio("/v2/Flows/{Sid}/TestUsers"),
            path_params=[param[str]("Sid", sid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str]]("TestUsers", test_users)),
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[StudioV2FlowTestUser],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncStudioV2FlowTestUserApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def fetch_test_user(
        self, sid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StudioV2FlowTestUser, RawError]:
        """Fetch flow test users

        Args:
            sid: Unique identifier of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_studio("/v2/Flows/{Sid}/TestUsers"),
            path_params=[param[str]("Sid", sid)],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[StudioV2FlowTestUser],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_test_user(
        self, sid: str, test_users: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StudioV2FlowTestUser, RawError]:
        """Update flow test users

        Args:
            sid: Unique identifier of the flow.
            test_users: List of test user identities that can test draft versions of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_twilio_studio("/v2/Flows/{Sid}/TestUsers"),
            path_params=[param[str]("Sid", sid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str]]("TestUsers", test_users)),
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[StudioV2FlowTestUser],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
