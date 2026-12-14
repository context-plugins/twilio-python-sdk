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
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..models.api_v2010_account_recording_recording_transcription import ApiV2010AccountRecordingRecordingTranscription
from ..models.list_recording_transcription_response import ListRecordingTranscriptionResponse
from ..server.server import Server


class Api20100401RecordingTranscription:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Api20100401RecordingTranscriptionWithRawResponse(client, server, auth)

    def delete_recording_transcription(
        self, account_sid: str, recording_sid: str, sid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """References to text transcriptions of call recordings

        Args:
            account_sid: The SID of the `Account <https://www.twilio.com/docs/iam/api/account>`__ that created the
                Transcription resources to delete.
            recording_sid: The SID of the `Recording <https://www.twilio.com/docs/voice/api/recording>`__ that created
                the transcription to delete.
            sid: The Twilio-provided string that uniquely identifies the Transcription resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The resource was deleted successfully.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_recording_transcription(
                account_sid, recording_sid, sid, request_options=request_options
            ),
        )

    def fetch_recording_transcription(
        self, account_sid: str, recording_sid: str, sid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiV2010AccountRecordingRecordingTranscription:
        """References to text transcriptions of call recordings

        Args:
            account_sid: The SID of the `Account <https://www.twilio.com/docs/iam/api/account>`__ that created the
                Transcription resource to fetch.
            recording_sid: The SID of the `Recording <https://www.twilio.com/docs/voice/api/recording>`__ that created
                the transcription to fetch.
            sid: The Twilio-provided string that uniquely identifies the Transcription resource to fetch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.fetch_recording_transcription(
                account_sid, recording_sid, sid, request_options=request_options
            ),
        )

    def list_recording_transcription(
        self,
        account_sid: str,
        recording_sid: str,
        *,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRecordingTranscriptionResponse:
        """References to text transcriptions of call recordings

        Args:
            account_sid: The SID of the `Account <https://www.twilio.com/docs/iam/api/account>`__ that created the
                Transcription resources to read.
            recording_sid: The SID of the `Recording <https://www.twilio.com/docs/voice/api/recording>`__ that created
                the transcriptions to read.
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
            self._with_raw_response.list_recording_transcription(
                account_sid,
                recording_sid,
                page_size=page_size,
                page=page,
                page_token=page_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> Api20100401RecordingTranscriptionWithRawResponse:
        return self._with_raw_response


class AsyncApi20100401RecordingTranscription:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApi20100401RecordingTranscriptionWithRawResponse(client, server, auth)

    async def delete_recording_transcription(
        self,
        account_sid: str,
        recording_sid: str,
        sid: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """References to text transcriptions of call recordings

        Args:
            account_sid: The SID of the `Account <https://www.twilio.com/docs/iam/api/account>`__ that created the
                Transcription resources to delete.
            recording_sid: The SID of the `Recording <https://www.twilio.com/docs/voice/api/recording>`__ that created
                the transcription to delete.
            sid: The Twilio-provided string that uniquely identifies the Transcription resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The resource was deleted successfully.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_recording_transcription(
                account_sid, recording_sid, sid, request_options=request_options
            ),
        )

    async def fetch_recording_transcription(
        self,
        account_sid: str,
        recording_sid: str,
        sid: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV2010AccountRecordingRecordingTranscription:
        """References to text transcriptions of call recordings

        Args:
            account_sid: The SID of the `Account <https://www.twilio.com/docs/iam/api/account>`__ that created the
                Transcription resource to fetch.
            recording_sid: The SID of the `Recording <https://www.twilio.com/docs/voice/api/recording>`__ that created
                the transcription to fetch.
            sid: The Twilio-provided string that uniquely identifies the Transcription resource to fetch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.fetch_recording_transcription(
                account_sid, recording_sid, sid, request_options=request_options
            ),
        )

    async def list_recording_transcription(
        self,
        account_sid: str,
        recording_sid: str,
        *,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRecordingTranscriptionResponse:
        """References to text transcriptions of call recordings

        Args:
            account_sid: The SID of the `Account <https://www.twilio.com/docs/iam/api/account>`__ that created the
                Transcription resources to read.
            recording_sid: The SID of the `Recording <https://www.twilio.com/docs/voice/api/recording>`__ that created
                the transcriptions to read.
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
            await self._with_raw_response.list_recording_transcription(
                account_sid,
                recording_sid,
                page_size=page_size,
                page=page,
                page_token=page_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncApi20100401RecordingTranscriptionWithRawResponse:
        return self._with_raw_response


class Api20100401RecordingTranscriptionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_recording_transcription(
        self, account_sid: str, recording_sid: str, sid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """References to text transcriptions of call recordings

        Args:
            account_sid: The SID of the `Account <https://www.twilio.com/docs/iam/api/account>`__ that created the
                Transcription resources to delete.
            recording_sid: The SID of the `Recording <https://www.twilio.com/docs/voice/api/recording>`__ that created
                the transcription to delete.
            sid: The Twilio-provided string that uniquely identifies the Transcription resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/2010-04-01/Accounts/{AccountSid}/Recordings/{RecordingSid}/Transcriptions/{Sid}.json"
            ),
            path_params=[
                param[str]("AccountSid", account_sid),
                param[str]("RecordingSid", recording_sid),
                param[str]("Sid", sid),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def fetch_recording_transcription(
        self, account_sid: str, recording_sid: str, sid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV2010AccountRecordingRecordingTranscription, RawError]:
        """References to text transcriptions of call recordings

        Args:
            account_sid: The SID of the `Account <https://www.twilio.com/docs/iam/api/account>`__ that created the
                Transcription resource to fetch.
            recording_sid: The SID of the `Recording <https://www.twilio.com/docs/voice/api/recording>`__ that created
                the transcription to fetch.
            sid: The Twilio-provided string that uniquely identifies the Transcription resource to fetch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2010-04-01/Accounts/{AccountSid}/Recordings/{RecordingSid}/Transcriptions/{Sid}.json"
            ),
            path_params=[
                param[str]("AccountSid", account_sid),
                param[str]("RecordingSid", recording_sid),
                param[str]("Sid", sid),
            ],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[ApiV2010AccountRecordingRecordingTranscription],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_recording_transcription(
        self,
        account_sid: str,
        recording_sid: str,
        *,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecordingTranscriptionResponse, RawError]:
        """References to text transcriptions of call recordings

        Args:
            account_sid: The SID of the `Account <https://www.twilio.com/docs/iam/api/account>`__ that created the
                Transcription resources to read.
            recording_sid: The SID of the `Recording <https://www.twilio.com/docs/voice/api/recording>`__ that created
                the transcriptions to read.
            page_size: How many resources to return in each list page. The default is 50, and the maximum is 1000.
            page: The page index. This value is simply for client state.
            page_token: The page token. This is provided by the API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2010-04-01/Accounts/{AccountSid}/Recordings/{RecordingSid}/Transcriptions.json"
            ),
            path_params=[param[str]("AccountSid", account_sid), param[str]("RecordingSid", recording_sid)],
            query_params=[
                param[int | None]("PageSize", page_size),
                param[int | None]("Page", page),
                param[str | None]("PageToken", page_token),
            ],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[ListRecordingTranscriptionResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncApi20100401RecordingTranscriptionWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def delete_recording_transcription(
        self,
        account_sid: str,
        recording_sid: str,
        sid: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """References to text transcriptions of call recordings

        Args:
            account_sid: The SID of the `Account <https://www.twilio.com/docs/iam/api/account>`__ that created the
                Transcription resources to delete.
            recording_sid: The SID of the `Recording <https://www.twilio.com/docs/voice/api/recording>`__ that created
                the transcription to delete.
            sid: The Twilio-provided string that uniquely identifies the Transcription resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/2010-04-01/Accounts/{AccountSid}/Recordings/{RecordingSid}/Transcriptions/{Sid}.json"
            ),
            path_params=[
                param[str]("AccountSid", account_sid),
                param[str]("RecordingSid", recording_sid),
                param[str]("Sid", sid),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def fetch_recording_transcription(
        self,
        account_sid: str,
        recording_sid: str,
        sid: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV2010AccountRecordingRecordingTranscription, RawError]:
        """References to text transcriptions of call recordings

        Args:
            account_sid: The SID of the `Account <https://www.twilio.com/docs/iam/api/account>`__ that created the
                Transcription resource to fetch.
            recording_sid: The SID of the `Recording <https://www.twilio.com/docs/voice/api/recording>`__ that created
                the transcription to fetch.
            sid: The Twilio-provided string that uniquely identifies the Transcription resource to fetch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2010-04-01/Accounts/{AccountSid}/Recordings/{RecordingSid}/Transcriptions/{Sid}.json"
            ),
            path_params=[
                param[str]("AccountSid", account_sid),
                param[str]("RecordingSid", recording_sid),
                param[str]("Sid", sid),
            ],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[ApiV2010AccountRecordingRecordingTranscription],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_recording_transcription(
        self,
        account_sid: str,
        recording_sid: str,
        *,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecordingTranscriptionResponse, RawError]:
        """References to text transcriptions of call recordings

        Args:
            account_sid: The SID of the `Account <https://www.twilio.com/docs/iam/api/account>`__ that created the
                Transcription resources to read.
            recording_sid: The SID of the `Recording <https://www.twilio.com/docs/voice/api/recording>`__ that created
                the transcriptions to read.
            page_size: How many resources to return in each list page. The default is 50, and the maximum is 1000.
            page: The page index. This value is simply for client state.
            page_token: The page token. This is provided by the API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2010-04-01/Accounts/{AccountSid}/Recordings/{RecordingSid}/Transcriptions.json"
            ),
            path_params=[param[str]("AccountSid", account_sid), param[str]("RecordingSid", recording_sid)],
            query_params=[
                param[int | None]("PageSize", page_size),
                param[int | None]("Page", page),
                param[str | None]("PageToken", page_token),
            ],
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[ListRecordingTranscriptionResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
