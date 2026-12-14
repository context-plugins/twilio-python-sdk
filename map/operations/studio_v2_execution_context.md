<!-- Generated file — do not edit; regenerated with the SDK. -->

# StudioV2ExecutionContext — operations

Accessor: `client.studio_v2_execution_context` · Source: `twilio_sdk/apis/studio_v2_execution_context.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.studio_v2_execution_context.fetch_execution_context2

- **Route**: `GET /v2/Flows/{FlowSid}/Executions/{ExecutionSid}/Context`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_studio`
- **Signature**: `def fetch_execution_context2(flow_sid: str, execution_sid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_sid`, `execution_sid`
- **Params**: `flow_sid` — path `FlowSid` · `execution_sid` — path `ExecutionSid`
- **Returns (parsed)**: `StudioV2FlowExecutionExecutionContext`
- **Returns (raw)**: `ApiResult[StudioV2FlowExecutionExecutionContext, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `StudioV2FlowExecutionExecutionContext` | `twilio_sdk/models/studio_v2_flow_execution_execution_context.py` |

