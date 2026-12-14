<!-- Generated file — do not edit; regenerated with the SDK. -->

# NumbersV1SenderIdRegistration — operations

Accessor: `client.numbers_v1_sender_id_registration` · Source: `twilio_sdk/apis/numbers_v1_sender_id_registration.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.numbers_v1_sender_id_registration.create_sender_id_registration

- **Route**: `POST /v1/SenderIdRegistrations`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_numbers`
- **Signature**: `def create_sender_id_registration(body: NumbersV1CreateEmbeddedRegistrationRequest | NumbersV1CreateEmbeddedRegistrationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `NumbersV1CreateEmbeddedRegistrationResponse`
- **Returns (raw)**: `ApiResult[NumbersV1CreateEmbeddedRegistrationResponse, CreateSenderIdRegistrationErrorBody]`
- **Error**: `CreateSenderIdRegistrationErrorBody` — **Case A (typed)**
- **Error arms**: `V1SenderIdRegistrations400ErrorCreateSenderIdRegistration` [400] · `V1SenderIdRegistrations500ErrorCreateSenderIdRegistration` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NumbersV1CreateEmbeddedRegistrationRequest` | `twilio_sdk/models/numbers_v1_create_embedded_registration_request.py` |
| `NumbersV1CreateEmbeddedRegistrationRequestDict` | `twilio_sdk/models/numbers_v1_create_embedded_registration_request.py` |
| `NumbersV1CreateEmbeddedRegistrationResponse` | `twilio_sdk/models/numbers_v1_create_embedded_registration_response.py` |
| `CreateSenderIdRegistrationErrorBody` | `twilio_sdk/errors/create_sender_id_registration_error.py` |
| `V1SenderIdRegistrations400ErrorCreateSenderIdRegistration` | `twilio_sdk/models/v1_sender_id_registrations400_error_create_sender_id_registration.py` |
| `V1SenderIdRegistrations500ErrorCreateSenderIdRegistration` | `twilio_sdk/models/v1_sender_id_registrations500_error_create_sender_id_registration.py` |

