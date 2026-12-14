<!-- Generated file — do not edit; regenerated with the SDK. -->

# ConversationsV2CommunicationApi — operations

Accessor: `client.conversations_v2_communication_api` · Source: `twilio_sdk/apis/conversations_v2_communication_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.conversations_v2_communication_api.create_communication_in_conversation

- **Route**: `POST /v2/Conversations/{ConversationSid}/Communications`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_conversations`
- **Signature**: `def create_communication_in_conversation(conversation_sid: str, *, body: V2ConversationsCommunicationsRequest | V2ConversationsCommunicationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `conversation_sid`
- **Params**: `conversation_sid` — path `ConversationSid` · `body` — JSON body
- **Returns (parsed)**: `ConversationsV2Communication`
- **Returns (raw)**: `ApiResult[ConversationsV2Communication, CreateCommunicationInConversationErrorBody]`
- **Error**: `CreateCommunicationInConversationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestModel` [400] · `NotFoundModel` [404] · `TooManyRequestsModel` [429] · `InternalServerErrorModel` [500] · `ServiceUnavailableModel` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ConversationsCommunicationsRequest` | `twilio_sdk/models/v2_conversations_communications_request.py` |
| `V2ConversationsCommunicationsRequestDict` | `twilio_sdk/models/v2_conversations_communications_request.py` |
| `ConversationsV2Communication` | `twilio_sdk/models/conversations_v2_communication.py` |
| `CreateCommunicationInConversationErrorBody` | `twilio_sdk/errors/create_communication_in_conversation_error.py` |
| `BadRequestModel` | `twilio_sdk/models/bad_request_model.py` |
| `NotFoundModel` | `twilio_sdk/models/not_found_model.py` |
| `TooManyRequestsModel` | `twilio_sdk/models/too_many_requests_model.py` |
| `InternalServerErrorModel` | `twilio_sdk/models/internal_server_error_model.py` |
| `ServiceUnavailableModel` | `twilio_sdk/models/service_unavailable_model.py` |

### client.conversations_v2_communication_api.fetch_communication

- **Route**: `GET /v2/Conversations/{ConversationSid}/Communications/{Sid}`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_conversations`
- **Signature**: `def fetch_communication(conversation_sid: str, sid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `conversation_sid`, `sid`
- **Params**: `conversation_sid` — path `ConversationSid` · `sid` — path `Sid`
- **Returns (parsed)**: `ConversationsV2Communication`
- **Returns (raw)**: `ApiResult[ConversationsV2Communication, FetchCommunicationErrorBody]`
- **Error**: `FetchCommunicationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestModel` [400] · `NotFoundModel` [404] · `TooManyRequestsModel` [429] · `InternalServerErrorModel` [500] · `ServiceUnavailableModel` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConversationsV2Communication` | `twilio_sdk/models/conversations_v2_communication.py` |
| `FetchCommunicationErrorBody` | `twilio_sdk/errors/fetch_communication_error.py` |
| `BadRequestModel` | `twilio_sdk/models/bad_request_model.py` |
| `NotFoundModel` | `twilio_sdk/models/not_found_model.py` |
| `TooManyRequestsModel` | `twilio_sdk/models/too_many_requests_model.py` |
| `InternalServerErrorModel` | `twilio_sdk/models/internal_server_error_model.py` |
| `ServiceUnavailableModel` | `twilio_sdk/models/service_unavailable_model.py` |

### client.conversations_v2_communication_api.list_communication_by_conversation

- **Route**: `GET /v2/Conversations/{ConversationSid}/Communications`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_conversations`
- **Signature**: `def list_communication_by_conversation(conversation_sid: str, *, channel_id: str | None = None, page_size: int | None = 50, page_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `conversation_sid`
- **Params**: `conversation_sid` — path `ConversationSid` · `channel_id` — query `channelId` · `page_size` — query `pageSize` · `page_token` — query `pageToken`
- **Returns (parsed)**: `V2ConversationsCommunicationsResponse`
- **Returns (raw)**: `ApiResult[V2ConversationsCommunicationsResponse, ListCommunicationByConversationErrorBody]`
- **Error**: `ListCommunicationByConversationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestModel` [400] · `NotFoundModel` [404] · `TooManyRequestsModel` [429] · `InternalServerErrorModel` [500] · `ServiceUnavailableModel` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ConversationsCommunicationsResponse` | `twilio_sdk/models/v2_conversations_communications_response.py` |
| `ListCommunicationByConversationErrorBody` | `twilio_sdk/errors/list_communication_by_conversation_error.py` |
| `BadRequestModel` | `twilio_sdk/models/bad_request_model.py` |
| `NotFoundModel` | `twilio_sdk/models/not_found_model.py` |
| `TooManyRequestsModel` | `twilio_sdk/models/too_many_requests_model.py` |
| `InternalServerErrorModel` | `twilio_sdk/models/internal_server_error_model.py` |
| `ServiceUnavailableModel` | `twilio_sdk/models/service_unavailable_model.py` |

