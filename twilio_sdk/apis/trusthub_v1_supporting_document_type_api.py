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
from ..models.list_supporting_document_type_response_twilio_trusthub import (
    ListSupportingDocumentTypeResponseTwilioTrusthub,
)
from ..models.trusthub_v1_supporting_document_type import TrusthubV1SupportingDocumentType
from ..server.server import Server


class TrusthubV1SupportingDocumentTypeApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TrusthubV1SupportingDocumentTypeApiWithRawResponse(client, server, auth)

    def fetch_supporting_document_type2(
        self, sid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> TrusthubV1SupportingDocumentType:
        """Fetch a specific Supporting Document Type Instance.

        Args:
            sid: The unique string that identifies the Supporting Document Type resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.fetch_supporting_document_type2(sid, request_options=request_options))

    def list_supporting_document_type2(
        self,
        *,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSupportingDocumentTypeResponseTwilioTrusthub:
        """Retrieve a list of all Supporting Document Types.

        Args:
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
            self._with_raw_response.list_supporting_document_type2(
                page_size=page_size, page=page, page_token=page_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TrusthubV1SupportingDocumentTypeApiWithRawResponse:
        return self._with_raw_response


class AsyncTrusthubV1SupportingDocumentTypeApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTrusthubV1SupportingDocumentTypeApiWithRawResponse(client, server, auth)

    async def fetch_supporting_document_type2(
        self, sid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TrusthubV1SupportingDocumentType:
        """Fetch a specific Supporting Document Type Instance.

        Args:
            sid: The unique string that identifies the Supporting Document Type resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.fetch_supporting_document_type2(sid, request_options=request_options)
        )

    async def list_supporting_document_type2(
        self,
        *,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSupportingDocumentTypeResponseTwilioTrusthub:
        """Retrieve a list of all Supporting Document Types.

        Args:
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
            await self._with_raw_response.list_supporting_document_type2(
                page_size=page_size, page=page, page_token=page_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTrusthubV1SupportingDocumentTypeApiWithRawResponse:
        return self._with_raw_response


class TrusthubV1SupportingDocumentTypeApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def fetch_supporting_document_type2(
        self, sid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TrusthubV1SupportingDocumentType, RawError]:
        """Fetch a specific Supporting Document Type Instance.

        Args:
            sid: The unique string that identifies the Supporting Document Type resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_trusthub("/v1/SupportingDocumentTypes/{Sid}"),
            path_params=[param[str]("Sid", sid)],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[TrusthubV1SupportingDocumentType],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_supporting_document_type2(
        self,
        *,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSupportingDocumentTypeResponseTwilioTrusthub, RawError]:
        """Retrieve a list of all Supporting Document Types.

        Args:
            page_size: How many resources to return in each list page. The default is 50, and the maximum is 1000.
            page: The page index. This value is simply for client state.
            page_token: The page token. This is provided by the API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_trusthub("/v1/SupportingDocumentTypes"),
            query_params=[
                param[int | None]("PageSize", page_size),
                param[int | None]("Page", page),
                param[str | None]("PageToken", page_token),
            ],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[ListSupportingDocumentTypeResponseTwilioTrusthub],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTrusthubV1SupportingDocumentTypeApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def fetch_supporting_document_type2(
        self, sid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TrusthubV1SupportingDocumentType, RawError]:
        """Fetch a specific Supporting Document Type Instance.

        Args:
            sid: The unique string that identifies the Supporting Document Type resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_trusthub("/v1/SupportingDocumentTypes/{Sid}"),
            path_params=[param[str]("Sid", sid)],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[TrusthubV1SupportingDocumentType],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_supporting_document_type2(
        self,
        *,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSupportingDocumentTypeResponseTwilioTrusthub, RawError]:
        """Retrieve a list of all Supporting Document Types.

        Args:
            page_size: How many resources to return in each list page. The default is 50, and the maximum is 1000.
            page: The page index. This value is simply for client state.
            page_token: The page token. This is provided by the API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_twilio_trusthub("/v1/SupportingDocumentTypes"),
            query_params=[
                param[int | None]("PageSize", page_size),
                param[int | None]("Page", page),
                param[str | None]("PageToken", page_token),
            ],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[ListSupportingDocumentTypeResponseTwilioTrusthub],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
