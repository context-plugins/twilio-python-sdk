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
from ..models.create_passkeys_challenge_request import (
    CreatePasskeysChallengeRequest,
    CreatePasskeysChallengeRequestDict,
)
from ..models.v2_services_passkeys_challenges_response import V2ServicesPasskeysChallengesResponse
from ..server.server import Server


class VerifyV2NewChallenge:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VerifyV2NewChallengeWithRawResponse(client, server, auth)

    def create_challenge_passkeys(
        self,
        service_sid: str,
        body: CreatePasskeysChallengeRequest | CreatePasskeysChallengeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V2ServicesPasskeysChallengesResponse:
        """Create a Passkeys Challenge

        Args:
            service_sid: The unique SID identifier of the Service.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_challenge_passkeys(service_sid, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> VerifyV2NewChallengeWithRawResponse:
        return self._with_raw_response


class AsyncVerifyV2NewChallenge:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVerifyV2NewChallengeWithRawResponse(client, server, auth)

    async def create_challenge_passkeys(
        self,
        service_sid: str,
        body: CreatePasskeysChallengeRequest | CreatePasskeysChallengeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V2ServicesPasskeysChallengesResponse:
        """Create a Passkeys Challenge

        Args:
            service_sid: The unique SID identifier of the Service.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_challenge_passkeys(service_sid, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncVerifyV2NewChallengeWithRawResponse:
        return self._with_raw_response


class VerifyV2NewChallengeWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_challenge_passkeys(
        self,
        service_sid: str,
        body: CreatePasskeysChallengeRequest | CreatePasskeysChallengeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V2ServicesPasskeysChallengesResponse, RawError]:
        """Create a Passkeys Challenge

        Args:
            service_sid: The unique SID identifier of the Service.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_twilio_verify("/v2/Services/{ServiceSid}/Passkeys/Challenges"),
            path_params=[param[str]("ServiceSid", service_sid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreatePasskeysChallengeRequest | CreatePasskeysChallengeRequestDict](body),
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=json_decoder[V2ServicesPasskeysChallengesResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVerifyV2NewChallengeWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_challenge_passkeys(
        self,
        service_sid: str,
        body: CreatePasskeysChallengeRequest | CreatePasskeysChallengeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V2ServicesPasskeysChallengesResponse, RawError]:
        """Create a Passkeys Challenge

        Args:
            service_sid: The unique SID identifier of the Service.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_twilio_verify("/v2/Services/{ServiceSid}/Passkeys/Challenges"),
            path_params=[param[str]("ServiceSid", service_sid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreatePasskeysChallengeRequest | CreatePasskeysChallengeRequestDict](body),
            auth_scheme=self._auth.account_sid_auth_token,
            decoder=async_json_decoder[V2ServicesPasskeysChallengesResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
