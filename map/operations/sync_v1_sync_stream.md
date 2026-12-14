<!-- Generated file — do not edit; regenerated with the SDK. -->

# SyncV1SyncStream — operations

Accessor: `client.sync_v1_sync_stream` · Source: `twilio_sdk/apis/sync_v1_sync_stream.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.sync_v1_sync_stream.create_sync_stream

- **Route**: `POST /v1/Services/{ServiceSid}/Streams`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_sync`
- **Signature**: `def create_sync_stream(service_sid: str, *, unique_name: str | None = None, ttl: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `service_sid`
- **Params**: `service_sid` — path `ServiceSid` · `unique_name` — form field `UniqueName` · `ttl` — form field `Ttl`
- **Returns (parsed)**: `SyncV1ServiceSyncStream`
- **Returns (raw)**: `ApiResult[SyncV1ServiceSyncStream, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `SyncV1ServiceSyncStream` | `twilio_sdk/models/sync_v1_service_sync_stream.py` |

### client.sync_v1_sync_stream.delete_sync_stream

- **Route**: `DELETE /v1/Services/{ServiceSid}/Streams/{Sid}`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_sync`
- **Signature**: `def delete_sync_stream(service_sid: str, sid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `service_sid`, `sid`
- **Params**: `service_sid` — path `ServiceSid` · `sid` — path `Sid`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

### client.sync_v1_sync_stream.fetch_sync_stream

- **Route**: `GET /v1/Services/{ServiceSid}/Streams/{Sid}`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_sync`
- **Signature**: `def fetch_sync_stream(service_sid: str, sid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `service_sid`, `sid`
- **Params**: `service_sid` — path `ServiceSid` · `sid` — path `Sid`
- **Returns (parsed)**: `SyncV1ServiceSyncStream`
- **Returns (raw)**: `ApiResult[SyncV1ServiceSyncStream, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `SyncV1ServiceSyncStream` | `twilio_sdk/models/sync_v1_service_sync_stream.py` |

### client.sync_v1_sync_stream.list_sync_stream

- **Route**: `GET /v1/Services/{ServiceSid}/Streams`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_sync`
- **Signature**: `def list_sync_stream(service_sid: str, *, page_size: int | None = None, page: int | None = None, page_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `service_sid`
- **Params**: `service_sid` — path `ServiceSid` · `page_size` — query `PageSize` · `page` — query `Page` · `page_token` — query `PageToken`
- **Returns (parsed)**: `ListSyncStreamResponse`
- **Returns (raw)**: `ApiResult[ListSyncStreamResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ListSyncStreamResponse` | `twilio_sdk/models/list_sync_stream_response.py` |

### client.sync_v1_sync_stream.update_sync_stream

- **Route**: `POST /v1/Services/{ServiceSid}/Streams/{Sid}`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_sync`
- **Signature**: `def update_sync_stream(service_sid: str, sid: str, *, ttl: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `service_sid`, `sid`
- **Params**: `service_sid` — path `ServiceSid` · `sid` — path `Sid` · `ttl` — form field `Ttl`
- **Returns (parsed)**: `SyncV1ServiceSyncStream`
- **Returns (raw)**: `ApiResult[SyncV1ServiceSyncStream, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `SyncV1ServiceSyncStream` | `twilio_sdk/models/sync_v1_service_sync_stream.py` |

