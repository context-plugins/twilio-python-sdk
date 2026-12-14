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
from ..models.studio_v1_flow_execution_execution_step_execution_step_context import (
    StudioV1FlowExecutionExecutionStepExecutionStepContext,
)
from ..server.server import Server


class StudioV1ExecutionStepContext:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StudioV1ExecutionStepContextWithRawResponse(client, server, auth)

    def fetch_execution_step_context(
        self, flow_sid: str, execution_sid: str, step_sid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StudioV1FlowExecutionExecutionStepExecutionStepContext:
        """Retrieve the context for an Execution Step.

        Args:
            flow_sid: The SID of the Flow with the Step to fetch.
            execution_sid: The SID of the Execution resource with the Step to fetch.
            step_sid: The SID of the Step to fetch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.fetch_execution_step_context(
                flow_sid, execution_sid, step_sid, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> StudioV1ExecutionStepContextWithRawResponse:
        return self._with_raw_response


class AsyncStudioV1ExecutionStepContext:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStudioV1ExecutionStepContextWithRawResponse(client, server, auth)

    async def fetch_execution_step_context(
        self,
        flow_sid: str,
        execution_sid: str,
        step_sid: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StudioV1FlowExecutionExecutionStepExecutionStepContext:
        """Retrieve the context for an Execution Step.

        Args:
            flow_sid: The SID of the Flow with the Step to fetch.
            execution_sid: The SID of the Execution resource with the Step to fetch.
            step_sid: The SID of the Step to fetch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.fetch_execution_step_context(
                flow_sid, execution_sid, step_sid, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStudioV1ExecutionStepContextWithRawResponse:
        return self._with_raw_response


class StudioV1ExecutionStepContextWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def fetch_execution_step_context(
        self, flow_sid: str, execution_sid: str, step_sid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StudioV1FlowExecutionExecutionStepExecutionStepContext, RawError]:
        """Retrieve the context for an Execution Step.

        Args:
            flow_sid: The SID of the Flow with the Step to fetch.
            execution_sid: The SID of the Execution resource with the Step to fetch.
            step_sid: The SID of the Step to fetch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_studio(
                "/v1/Flows/{FlowSid}/Executions/{ExecutionSid}/Steps/{StepSid}/Context"
            ),
            path_params=[
                param[str]("FlowSid", flow_sid),
                param[str]("ExecutionSid", execution_sid),
                param[str]("StepSid", step_sid),
            ],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[StudioV1FlowExecutionExecutionStepExecutionStepContext],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncStudioV1ExecutionStepContextWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def fetch_execution_step_context(
        self,
        flow_sid: str,
        execution_sid: str,
        step_sid: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StudioV1FlowExecutionExecutionStepExecutionStepContext, RawError]:
        """Retrieve the context for an Execution Step.

        Args:
            flow_sid: The SID of the Flow with the Step to fetch.
            execution_sid: The SID of the Execution resource with the Step to fetch.
            step_sid: The SID of the Step to fetch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_studio(
                "/v1/Flows/{FlowSid}/Executions/{ExecutionSid}/Steps/{StepSid}/Context"
            ),
            path_params=[
                param[str]("FlowSid", flow_sid),
                param[str]("ExecutionSid", execution_sid),
                param[str]("StepSid", step_sid),
            ],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[StudioV1FlowExecutionExecutionStepExecutionStepContext],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
