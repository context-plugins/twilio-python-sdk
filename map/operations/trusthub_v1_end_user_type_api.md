<!-- Generated file — do not edit; regenerated with the SDK. -->

# TrusthubV1EndUserTypeApi — operations

Accessor: `client.trusthub_v1_end_user_type_api` · Source: `twilio_sdk/apis/trusthub_v1_end_user_type_api.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.trusthub_v1_end_user_type_api.fetch_end_user_type2

- **Route**: `GET /v1/EndUserTypes/{Sid}`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_trusthub`
- **Signature**: `def fetch_end_user_type2(sid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sid`
- **Params**: `sid` — path `Sid`
- **Returns (parsed)**: `TrusthubV1EndUserType`
- **Returns (raw)**: `ApiResult[TrusthubV1EndUserType, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `TrusthubV1EndUserType` | `twilio_sdk/models/trusthub_v1_end_user_type.py` |

### client.trusthub_v1_end_user_type_api.list_end_user_type2

- **Route**: `GET /v1/EndUserTypes`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_trusthub`
- **Signature**: `def list_end_user_type2(*, page_size: int | None = None, page: int | None = None, page_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page_size` — query `PageSize` · `page` — query `Page` · `page_token` — query `PageToken`
- **Returns (parsed)**: `ListEndUserTypeResponseTwilioTrusthub`
- **Returns (raw)**: `ApiResult[ListEndUserTypeResponseTwilioTrusthub, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ListEndUserTypeResponseTwilioTrusthub` | `twilio_sdk/models/list_end_user_type_response_twilio_trusthub.py` |

