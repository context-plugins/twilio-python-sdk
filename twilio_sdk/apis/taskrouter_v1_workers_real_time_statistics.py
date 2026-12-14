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
from ..models.taskrouter_v1_workspace_worker_workers_real_time_statistics import (
    TaskrouterV1WorkspaceWorkerWorkersRealTimeStatistics,
)
from ..server.server import Server


class TaskrouterV1WorkersRealTimeStatistics:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TaskrouterV1WorkersRealTimeStatisticsWithRawResponse(client, server, auth)

    def fetch_workers_real_time_statistics(
        self,
        workspace_sid: str,
        *,
        task_channel: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TaskrouterV1WorkspaceWorkerWorkersRealTimeStatistics:
        """Send a ``GET`` request.

        Args:
            workspace_sid: The SID of the Workspace with the resource to fetch.
            task_channel: Only calculate real-time statistics on this TaskChannel. Can be the TaskChannel's SID or its
                ``unique_name``, such as ``voice``, ``sms``, or ``default``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.fetch_workers_real_time_statistics(
                workspace_sid, task_channel=task_channel, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TaskrouterV1WorkersRealTimeStatisticsWithRawResponse:
        return self._with_raw_response


class AsyncTaskrouterV1WorkersRealTimeStatistics:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTaskrouterV1WorkersRealTimeStatisticsWithRawResponse(client, server, auth)

    async def fetch_workers_real_time_statistics(
        self,
        workspace_sid: str,
        *,
        task_channel: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TaskrouterV1WorkspaceWorkerWorkersRealTimeStatistics:
        """Send a ``GET`` request.

        Args:
            workspace_sid: The SID of the Workspace with the resource to fetch.
            task_channel: Only calculate real-time statistics on this TaskChannel. Can be the TaskChannel's SID or its
                ``unique_name``, such as ``voice``, ``sms``, or ``default``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.fetch_workers_real_time_statistics(
                workspace_sid, task_channel=task_channel, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTaskrouterV1WorkersRealTimeStatisticsWithRawResponse:
        return self._with_raw_response


class TaskrouterV1WorkersRealTimeStatisticsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def fetch_workers_real_time_statistics(
        self,
        workspace_sid: str,
        *,
        task_channel: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TaskrouterV1WorkspaceWorkerWorkersRealTimeStatistics, RawError]:
        """Send a ``GET`` request.

        Args:
            workspace_sid: The SID of the Workspace with the resource to fetch.
            task_channel: Only calculate real-time statistics on this TaskChannel. Can be the TaskChannel's SID or its
                ``unique_name``, such as ``voice``, ``sms``, or ``default``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_taskrouter(
                "/v1/Workspaces/{WorkspaceSid}/Workers/RealTimeStatistics"
            ),
            path_params=[param[str]("WorkspaceSid", workspace_sid)],
            query_params=[param[str | None]("TaskChannel", task_channel)],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[TaskrouterV1WorkspaceWorkerWorkersRealTimeStatistics],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTaskrouterV1WorkersRealTimeStatisticsWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def fetch_workers_real_time_statistics(
        self,
        workspace_sid: str,
        *,
        task_channel: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TaskrouterV1WorkspaceWorkerWorkersRealTimeStatistics, RawError]:
        """Send a ``GET`` request.

        Args:
            workspace_sid: The SID of the Workspace with the resource to fetch.
            task_channel: Only calculate real-time statistics on this TaskChannel. Can be the TaskChannel's SID or its
                ``unique_name``, such as ``voice``, ``sms``, or ``default``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_taskrouter(
                "/v1/Workspaces/{WorkspaceSid}/Workers/RealTimeStatistics"
            ),
            path_params=[param[str]("WorkspaceSid", workspace_sid)],
            query_params=[param[str | None]("TaskChannel", task_channel)],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[TaskrouterV1WorkspaceWorkerWorkersRealTimeStatistics],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
