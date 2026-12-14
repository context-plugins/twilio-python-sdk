<!-- Generated file — do not edit; regenerated with the SDK. -->

# StudioV2ExecutionStepContext — operations

Accessor: `client.studio_v2_execution_step_context` · Source: `twilio_sdk/apis/studio_v2_execution_step_context.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.studio_v2_execution_step_context.fetch_execution_step_context2

- **Route**: `GET /v2/Flows/{FlowSid}/Executions/{ExecutionSid}/Steps/{StepSid}/Context`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_studio`
- **Signature**: `def fetch_execution_step_context2(flow_sid: str, execution_sid: str, step_sid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_sid`, `execution_sid`, `step_sid`
- **Params**: `flow_sid` — path `FlowSid` · `execution_sid` — path `ExecutionSid` · `step_sid` — path `StepSid`
- **Returns (parsed)**: `StudioV2FlowExecutionExecutionStepExecutionStepContext`
- **Returns (raw)**: `ApiResult[StudioV2FlowExecutionExecutionStepExecutionStepContext, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `StudioV2FlowExecutionExecutionStepExecutionStepContext` | `twilio_sdk/models/studio_v2_flow_execution_execution_step_execution_step_context.py` |

