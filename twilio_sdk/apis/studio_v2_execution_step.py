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
from ..models.list_execution_step_response_twilio_studio import ListExecutionStepResponseTwilioStudio
from ..models.studio_v2_flow_execution_execution_step import StudioV2FlowExecutionExecutionStep
from ..server.server import Server


class StudioV2ExecutionStep:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StudioV2ExecutionStepWithRawResponse(client, server, auth)

    def fetch_execution_step2(
        self, flow_sid: str, execution_sid: str, sid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StudioV2FlowExecutionExecutionStep:
        """Retrieve a Step.

        Args:
            flow_sid: The SID of the Flow with the Step to fetch.
            execution_sid: The SID of the Execution resource with the Step to fetch.
            sid: The SID of the ExecutionStep resource to fetch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.fetch_execution_step2(flow_sid, execution_sid, sid, request_options=request_options)
        )

    def list_execution_step2(
        self,
        flow_sid: str,
        execution_sid: str,
        *,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListExecutionStepResponseTwilioStudio:
        """Retrieve a list of all Steps for an Execution.

        Args:
            flow_sid: The SID of the Flow with the Steps to read.
            execution_sid: The SID of the Execution with the Steps to read.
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
            self._with_raw_response.list_execution_step2(
                flow_sid,
                execution_sid,
                page_size=page_size,
                page=page,
                page_token=page_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> StudioV2ExecutionStepWithRawResponse:
        return self._with_raw_response


class AsyncStudioV2ExecutionStep:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStudioV2ExecutionStepWithRawResponse(client, server, auth)

    async def fetch_execution_step2(
        self, flow_sid: str, execution_sid: str, sid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StudioV2FlowExecutionExecutionStep:
        """Retrieve a Step.

        Args:
            flow_sid: The SID of the Flow with the Step to fetch.
            execution_sid: The SID of the Execution resource with the Step to fetch.
            sid: The SID of the ExecutionStep resource to fetch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.fetch_execution_step2(
                flow_sid, execution_sid, sid, request_options=request_options
            ),
        )

    async def list_execution_step2(
        self,
        flow_sid: str,
        execution_sid: str,
        *,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListExecutionStepResponseTwilioStudio:
        """Retrieve a list of all Steps for an Execution.

        Args:
            flow_sid: The SID of the Flow with the Steps to read.
            execution_sid: The SID of the Execution with the Steps to read.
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
            await self._with_raw_response.list_execution_step2(
                flow_sid,
                execution_sid,
                page_size=page_size,
                page=page,
                page_token=page_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStudioV2ExecutionStepWithRawResponse:
        return self._with_raw_response


class StudioV2ExecutionStepWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def fetch_execution_step2(
        self, flow_sid: str, execution_sid: str, sid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StudioV2FlowExecutionExecutionStep, RawError]:
        """Retrieve a Step.

        Args:
            flow_sid: The SID of the Flow with the Step to fetch.
            execution_sid: The SID of the Execution resource with the Step to fetch.
            sid: The SID of the ExecutionStep resource to fetch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_studio(
                "/v2/Flows/{FlowSid}/Executions/{ExecutionSid}/Steps/{Sid}"
            ),
            path_params=[
                param[str]("FlowSid", flow_sid),
                param[str]("ExecutionSid", execution_sid),
                param[str]("Sid", sid),
            ],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[StudioV2FlowExecutionExecutionStep],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_execution_step2(
        self,
        flow_sid: str,
        execution_sid: str,
        *,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListExecutionStepResponseTwilioStudio, RawError]:
        """Retrieve a list of all Steps for an Execution.

        Args:
            flow_sid: The SID of the Flow with the Steps to read.
            execution_sid: The SID of the Execution with the Steps to read.
            page_size: How many resources to return in each list page. The default is 50, and the maximum is 1000.
            page: The page index. This value is simply for client state.
            page_token: The page token. This is provided by the API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_studio("/v2/Flows/{FlowSid}/Executions/{ExecutionSid}/Steps"),
            path_params=[param[str]("FlowSid", flow_sid), param[str]("ExecutionSid", execution_sid)],
            query_params=[
                param[int | None]("PageSize", page_size),
                param[int | None]("Page", page),
                param[str | None]("PageToken", page_token),
            ],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[ListExecutionStepResponseTwilioStudio],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncStudioV2ExecutionStepWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def fetch_execution_step2(
        self, flow_sid: str, execution_sid: str, sid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StudioV2FlowExecutionExecutionStep, RawError]:
        """Retrieve a Step.

        Args:
            flow_sid: The SID of the Flow with the Step to fetch.
            execution_sid: The SID of the Execution resource with the Step to fetch.
            sid: The SID of the ExecutionStep resource to fetch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_studio(
                "/v2/Flows/{FlowSid}/Executions/{ExecutionSid}/Steps/{Sid}"
            ),
            path_params=[
                param[str]("FlowSid", flow_sid),
                param[str]("ExecutionSid", execution_sid),
                param[str]("Sid", sid),
            ],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[StudioV2FlowExecutionExecutionStep],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_execution_step2(
        self,
        flow_sid: str,
        execution_sid: str,
        *,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListExecutionStepResponseTwilioStudio, RawError]:
        """Retrieve a list of all Steps for an Execution.

        Args:
            flow_sid: The SID of the Flow with the Steps to read.
            execution_sid: The SID of the Execution with the Steps to read.
            page_size: How many resources to return in each list page. The default is 50, and the maximum is 1000.
            page: The page index. This value is simply for client state.
            page_token: The page token. This is provided by the API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_studio("/v2/Flows/{FlowSid}/Executions/{ExecutionSid}/Steps"),
            path_params=[param[str]("FlowSid", flow_sid), param[str]("ExecutionSid", execution_sid)],
            query_params=[
                param[int | None]("PageSize", page_size),
                param[int | None]("Page", page),
                param[str | None]("PageToken", page_token),
            ],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[ListExecutionStepResponseTwilioStudio],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
