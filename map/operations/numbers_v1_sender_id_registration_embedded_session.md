<!-- Generated file — do not edit; regenerated with the SDK. -->

# NumbersV1SenderIdRegistrationEmbeddedSession — operations

Accessor: `client.numbers_v1_sender_id_registration_embedded_session` · Source: `twilio_sdk/apis/numbers_v1_sender_id_registration_embedded_session.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.numbers_v1_sender_id_registration_embedded_session.create_sender_id_registration_embedded_session

- **Route**: `POST /v1/SenderIdRegistrations/{BundleSid}/EmbeddedSessions`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_numbers`
- **Signature**: `def create_sender_id_registration_embedded_session(bundle_sid: str, body: NumbersV1CreateEmbeddedSessionRequest | NumbersV1CreateEmbeddedSessionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `bundle_sid`, `body`
- **Params**: `bundle_sid` — path `BundleSid` · `body` — JSON body
- **Returns (parsed)**: `NumbersV1CreateEmbeddedSessionResponse`
- **Returns (raw)**: `ApiResult[NumbersV1CreateEmbeddedSessionResponse, CreateSenderIdRegistrationEmbeddedSessionErrorBody]`
- **Error**: `CreateSenderIdRegistrationEmbeddedSessionErrorBody` — **Case A (typed)**
- **Error arms**: `V1SenderIdRegistrationsEmbeddedSessions400ErrorCreateSenderIdRegistrationEmbeddedSession` [400] · `V1SenderIdRegistrationsEmbeddedSessions404ErrorCreateSenderIdRegistrationEmbeddedSession` [404] · `V1SenderIdRegistrationsEmbeddedSessions409ErrorCreateSenderIdRegistrationEmbeddedSession` [409] · `V1SenderIdRegistrationsEmbeddedSessions500ErrorCreateSenderIdRegistrationEmbeddedSession` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NumbersV1CreateEmbeddedSessionRequest` | `twilio_sdk/models/numbers_v1_create_embedded_session_request.py` |
| `NumbersV1CreateEmbeddedSessionRequestDict` | `twilio_sdk/models/numbers_v1_create_embedded_session_request.py` |
| `NumbersV1CreateEmbeddedSessionResponse` | `twilio_sdk/models/numbers_v1_create_embedded_session_response.py` |
| `CreateSenderIdRegistrationEmbeddedSessionErrorBody` | `twilio_sdk/errors/create_sender_id_registration_embedded_session_error.py` |
| `V1SenderIdRegistrationsEmbeddedSessions400ErrorCreateSenderIdRegistrationEmbeddedSession` | `twilio_sdk/models/v1_sender_id_registrations_embedded_sessions400_error_create_sender_id_registration_embedded_session.py` |
| `V1SenderIdRegistrationsEmbeddedSessions404ErrorCreateSenderIdRegistrationEmbeddedSession` | `twilio_sdk/models/v1_sender_id_registrations_embedded_sessions404_error_create_sender_id_registration_embedded_session.py` |
| `V1SenderIdRegistrationsEmbeddedSessions409ErrorCreateSenderIdRegistrationEmbeddedSession` | `twilio_sdk/models/v1_sender_id_registrations_embedded_sessions409_error_create_sender_id_registration_embedded_session.py` |
| `V1SenderIdRegistrationsEmbeddedSessions500ErrorCreateSenderIdRegistrationEmbeddedSession` | `twilio_sdk/models/v1_sender_id_registrations_embedded_sessions500_error_create_sender_id_registration_embedded_session.py` |

