<!-- Generated file — do not edit; regenerated with the SDK. -->

# SDK map — Twilio SDK (Python)

> A generated table of contents for this SDK. Consult this map and its sub-pages to learn signatures, error types, and server/auth wiring **by lookup**. Model shapes and enum values are *not* duplicated here — the map names the module declaring each type; read the shape there. Every name is the emitted spelling, so a wrong one fails at import rather than working silently.

|  |  |
| --- | --- |
| SDK display name | Twilio SDK |
| Root package | `twilio_sdk` |
| Distribution name | `twilio-sdk` |
| Requires | Python 3.10 or later |
| API spec version | `1.0.0` |
| Generator | APIMatic |

Staleness check: the API spec version above changes when the SDK is regenerated from a new spec, and the package version is what `pip show` reports for the installed SDK. If a lookup here fails at import, re-read the module named in the row.

All `Source` paths on this map and its sub-pages are relative to the **SDK root** — the directory holding this file and `pyproject.toml` — never to the page that carries them. Open them as-is from the SDK root; if the SDK sits under a subdirectory of a larger repo, prefix that subdirectory.

---

## Getting a client

### Synchronous client

```python
from twilio_sdk import TwilioSdkClient
from twilio_sdk.core import BasicAuthCredentials

client = TwilioSdkClient(
    account_sid_auth_token=BasicAuthCredentials(username="YOUR_USERNAME", password="YOUR_PASSWORD")
)

# TODO: call endpoints here -- see api-reference.md

client.close()
```

Alternatively, scope it — `with TwilioSdkClient(...) as client:` closes the pool on exit.

### Asynchronous client

```python
from asyncio import run

from twilio_sdk import AsyncTwilioSdkClient
from twilio_sdk.core import BasicAuthCredentials


async def main() -> None:
    client = AsyncTwilioSdkClient(
        account_sid_auth_token=BasicAuthCredentials(username="YOUR_USERNAME", password="YOUR_PASSWORD")
    )
    # TODO: call endpoints here, awaiting each -- see api-reference.md
    await client.aclose()


run(main())
```

Alternatively, scope it — `async with AsyncTwilioSdkClient(...) as client:` closes the pool on exit.

`AsyncClient` (`twilio_sdk/async_client.py`) mirrors `Client` method for method, each endpoint method a coroutine. It takes the same keywords, except that each client accepts only its own transport and — where the **Async Type** column differs — only its own flavour.

`Client` and `AsyncClient` are aliases of `TwilioSdkClient` and `AsyncTwilioSdkClient` — the names tracebacks and `repr()` show; all four import from the root.

`close()` / `aclose()` closes the transport even when you supplied one via `custom_http_client=` / `custom_async_http_client=`, and a closed client cannot be reused.

Every API group is a property on the client (e.g. `client.api20100401_account`). Every constructor argument is optional and keyword-only. Sources: `twilio_sdk/client.py`, `twilio_sdk/async_client.py`:

| Keyword | Sync Type | Async Type | Default |
| --- | --- | --- | --- |
| `server_config` | `ServerConfigOrDict \| None` | `ServerConfigOrDict \| None` | `None` |
| `timeout` | `float` | `float` | `30.0` seconds |
| `retry_options` | `int \| RetryOptionsOrDict \| None` | `int \| RetryOptionsOrDict \| None` | `None` |
| `logging_options` | `LoggingOptionsOrDict \| None` | `LoggingOptionsOrDict \| None` | `None` |
| `hooks` | `Sequence[SdkHook] \| SdkHooksDict \| None` | `Sequence[AsyncSdkHook] \| AsyncSdkHooksDict \| None` | `None` |
| `custom_http_client` | `HttpClient \| None` | — | `None` |
| `custom_async_http_client` | — | `AsyncHttpClient \| None` | `None` |
| `account_sid_auth_token` | `BasicAuthCredentialsOrDict \| Callable[[], BasicAuthCredentials] \| None` | `BasicAuthCredentialsOrDict \| Callable[[], Awaitable[BasicAuthCredentials]] \| None` | `None` |

The types those columns name — where each imports from and, for a credentials dict, its keys:

| Type | Import from | Shape |
| --- | --- | --- |
| `ServerConfigOrDict` | `twilio_sdk.server` | keys as the Servers & auth tables read |
| `RetryOptionsOrDict` | `twilio_sdk.core` | a retry count, `RetryOptions`, or a dict: `max_retries: int` · `initial_delay: float` · `backoff_factor: float` · `max_delay: float` · `max_jitter: float` · `status_codes_to_retry: frozenset[int]` · `http_methods_to_retry: frozenset[HttpMethod]` |
| `LoggingOptionsOrDict` | `twilio_sdk.core` | `LoggingOptions` or a dict: `log_request_headers: bool` · `log_response_headers: bool` · `log_request_body: bool` · `body_size_limit: int` · `redaction_placeholder: str` · `unmask_headers: AbstractSet[str]` · `mask_headers: AbstractSet[str]` · `mask_keys: AbstractSet[str]` |
| `SdkHook` | `twilio_sdk.core` | protocol — `before_request(request: HttpRequest, context: HookContext) -> HttpRequest` · `after_response(response: HttpResponse, context: HookContext) -> HttpResponse`; subclass it and override either, or pass plain functions as an `SdkHooksDict` |
| `SdkHooksDict` | `twilio_sdk.core` | dict — `on_request`: functions `(HttpRequest, HookContext) -> HttpRequest` · `on_response`: functions `(HttpResponse, HookContext) -> HttpResponse`; both optional, the `on_request` ones run first, any other key is ignored |
| `HttpClient` | `twilio_sdk.core` | protocol — `send(request: HttpRequest) -> HttpResponse` · `close()`; `send` returns once the head has arrived and never reads the body, and raises `SdkConnectionError` (from `core`; `SdkTimeoutError` for a timeout) when no response arrives, as the response's reads do for a body they cannot deliver, naming the call as `request.method` and `safe_url(request.url)` — anything else it raises is never retried |
| `BasicAuthCredentialsOrDict` | `twilio_sdk.core` | `BasicAuthCredentials` or a dict: `username: str` · `password: str` |
| `Callable` | `twilio_sdk.core` | — |
| `BasicAuthCredentials` | `twilio_sdk.core` | `username: str` · `password: str` |
| `AsyncSdkHook` | `twilio_sdk.core` | protocol — the same two methods as `async def`, taking `AsyncHookContext` and `AsyncHttpResponse`; `async def` functions go in an `AsyncSdkHooksDict` |
| `AsyncSdkHooksDict` | `twilio_sdk.core` | dict — the same two keys, each function `async def`, taking `AsyncHookContext` and, for a response, `AsyncHttpResponse` |
| `AsyncHttpClient` | `twilio_sdk.core` | protocol — `async send(request: HttpRequest) -> AsyncHttpResponse` · `async aclose()`; the same obligation, awaited |
| `Awaitable` | `twilio_sdk.core` | — |

### Retries — on by default

`retry_options` left at `None` applies the default `RetryOptions` policy below, so an unconfigured client **retries**: a request whose method is in `http_methods_to_retry` is sent again when it gets a status in `status_codes_to_retry`, or no response at all, and the last outcome reaches you only once its retries are spent. A body that cannot be re-sent byte for byte — a streamed file upload — is never retried. `retry_options=0` (or `{"max_retries": 0}`) turns retrying off; a bare count sets `max_retries` and leaves every other field at its default.

`RetryOptions` fields (source: `twilio_sdk/core/retries.py`). Pass only the fields you change; each one left out takes its default:

| Field | Type | Default |
| --- | --- | --- |
| `max_retries` | `int` | `3` |
| `initial_delay` | `float` (seconds) | `1.0` |
| `backoff_factor` | `float` | `2.0` |
| `max_delay` | `float` (seconds) | `60.0` |
| `max_jitter` | `float` (seconds) | `0.5` |
| `status_codes_to_retry` | `frozenset[int]` | `frozenset({408, 429, 500, 502, 503, 504})` |
| `http_methods_to_retry` | `frozenset[HttpMethod]` | `frozenset({"GET", "HEAD", "PUT", "OPTIONS"})` |

The wait before retry *n* is `initial_delay × backoff_factor^(n−1)` plus up to `max_jitter` of random delay, the sum capped at `max_delay`; a `Retry-After` header replaces it, trimmed to `max_delay`.

A single call overrides two of these through `request_options` (`twilio_sdk/core/request_options.py`): `max_retries` and `status_codes_to_retry`, each merged over the client's policy field by field — `request_options={"max_retries": 0}` turns retrying off for that one call and leaves every other call alone.

### Logging — off by default

Every HTTP exchange is written through the standard `logging` module under the `twilio_sdk` logger, and the SDK configures nothing itself. Set that logger's level to turn it on: INFO writes the request line and a 2xx response line, WARNING a non-2xx response line and each retry, ERROR a call that ends in an exception, and DEBUG the header dumps and the request body that the flags below turn on. Or set `TWILIO_SDK_LOG=info|debug` before the process starts: it sets the level, turns the three flags on for `debug`, and adds a stderr handler only where nothing listens.

`LoggingOptions` fields (source: `twilio_sdk/core/logging.py`). Pass only the fields you change; each one left out takes its default, and a name set you pass replaces its default:

| Field | Type | Default |
| --- | --- | --- |
| `log_request_headers` | `bool` | `False` |
| `log_response_headers` | `bool` | `False` |
| `log_request_body` | `bool` | `False` |
| `body_size_limit` | `int` (bytes) | `32768` |
| `redaction_placeholder` | `str` | `"REDACTED"` |
| `unmask_headers` | `AbstractSet[str]` | `frozenset()` |
| `mask_headers` | `AbstractSet[str]` | `frozenset()` |
| `mask_keys` | `AbstractSet[str]` | `frozenset({"sig", "signature", "access_token", "apikey", "api_key", "client_secret", "password", "refresh_token", "code", "assertion", "client_assertion"})` |

A single call is quietened through `request_options` (`twilio_sdk/core/request_options.py`): `log_level`, a `logging` level constant, is a floor below which that call's records are not written; it never turns a dump or the body on. A header value prints `REDACTED` unless its name is on the runtime's safe list, a query value unless its key is a paging name, and a form field whose key is in `mask_keys` always; a JSON body prints as sent; a response body is never logged.

### Hooks — none by default

A hook is caller code run on every attempt of every request, retries included (source: `twilio_sdk/core/hooks.py`). `before_request` runs after authentication and before the request line is logged, and returns the request to send: the one it was given, or a `dataclasses.replace` of it. `after_response` runs after the response line and the 401 check and before the retry decision, and returns the response the call acts on. The client's hooks run first, in order, then the call's.

A single call adds hooks through `request_options` (`twilio_sdk/core/request_options.py`): `hooks`, a list of hooks or an `SdkHooksDict`, appended to the client's and never replacing them. The client keeps the hooks it was given uncopied, so a list changed after construction is read by the next call. On the async client the per-call options are `AsyncRequestOptions`, whose `hooks` are `AsyncSdkHook` or an `AsyncSdkHooksDict`; a hook of the other flavour is a type error, and nothing is checked at run time.

A hook that raises ends the call with that exception, after any open response is closed. The one exception is `SdkConnectionError` raised from `before_request` naming the call, `safe_url(context.url)`: the attempt is retried as a failed send, under the same method and retry-count rules as a transport failure. Raised from `after_response`, it ends the call like any other exception.

---

## Error-handling model (read once — applies to every operation)

Every operation is reached in two response modes:

- **Parsed call.** Returns the decoded payload and raises `ApiError` on an error status, with the decoded body on `.error` and the status on `.status_code`.
- **Raw call.** Reached through `.with_raw_response`; returns `ApiResult` — `Success` or `Failure` — and never raises for an API error. Read `.payload` on a `Success` or `.error` on a `Failure`; both carry `.status_code` and `.headers`.

Everything a call raises derives from `SdkError`, so one `except SdkError` covers any number of calls; every member names the call as `.method` and `.url` and keeps what caused it on `__cause__`. Besides `ApiError`, three members raise in **both** modes: `ResponseDecodeError` for a body its declared type rejects, `SdkConnectionError` for no usable response (`SdkTimeoutError` when it timed out) and `AuthSchemeError` for a credential that could not be applied. `ApiError` and `ResponseDecodeError` are siblings, so `except ApiError` never catches a 2xx that broke its contract.

What `.error` holds is fixed per operation. There are two cases:

- **Case A — typed error.** The operation documents at least one error status, so `twilio_sdk/errors/` declares a union alias over the bodies those statuses map to — `RawError` is always its last arm, for any undocumented status — and `.error` is annotated with that alias. Narrow it with a `match` class pattern or `isinstance`. The operation blocks name the alias and the status each arm maps from.
- **Case B — raw error.** The operation documents no error status; `.error` is `RawError` (`twilio_sdk/core/results.py`): `status_code: int` · `content: bytes` · `text(encoding="utf-8"): str` · `json(): Any`.

Core runtime types (`twilio_sdk/core/`) — public members with their **declared types**, verbatim from source:

| Type | Public members | Source |
| --- | --- | --- |
| `SdkError` — the root of everything a call raises | `method: HttpMethod` · `url: str` — the path rendered, no query; the cause on `__cause__` | `twilio_sdk/core/exceptions.py` |
| `ApiError` — raised by every parsed call; `.error` is a Case A alias from `twilio_sdk/errors/` or `RawError` | `error: E` · `status_code: int` · `headers: Mapping[str, str]` · `method: HttpMethod` · `url: str` | `twilio_sdk/core/exceptions.py` |
| `ResponseDecodeError` — a body its declared type rejects, in both modes | `status_code: int` · `headers: Mapping[str, str]` · `method` · `url` | `twilio_sdk/core/exceptions.py` |
| `SdkConnectionError` — no usable response, in both modes | `method` · `url`; the HTTP library's exception on `__cause__` | `twilio_sdk/core/exceptions.py` |
| `SdkTimeoutError` — the `SdkConnectionError` that timed out | `timeout: float` · `method` · `url` | `twilio_sdk/core/exceptions.py` |
| `AuthSchemeError` — a credential that could not be applied, in both modes | `scheme_failures: tuple[Exception, ...]` · `method` · `url` | `twilio_sdk/core/exceptions.py` |
| `ApiResult[T, E]` — returned by every raw call; the `Success[T] \| Failure[E]` union | `payload: T` (on `Success`) · `error: E` (on `Failure`) · `status_code: int` · `headers: Mapping[str, str]` · `method: HttpMethod` · `url: str` (all four on either) | `twilio_sdk/core/results.py` |
| `RawError` | `status_code: int` · `content: bytes` · `text(encoding="utf-8"): str` · `json(): Any` | `twilio_sdk/core/results.py` |

Typed error bodies (the arms of a Case A alias) are ordinary models — no special handling. The operation's **Type sources** table gives the module that declares each one; read field names, declared types and JSON aliases there, as for any other model.

```python
try:
    response = client.create_lookup_phone_number_overrides("some example string", "some example string")
except ApiError as e:
    # Case A — typed error: e.error is CreateLookupPhoneNumberOverridesErrorBody.
    match e.error:
        case V2PhoneNumbersOverrides400ErrorModel():
            # Handle 400.
            print(e.status_code, e.error)
        case RawError():
            # Any other error status.
            print(e.status_code, e.error.text())
except ResponseDecodeError as e:
    # Body rejected by its declared type.
    print(f"{e.status_code}: undecodable body ({type(e.__cause__).__name__})")
except SdkTimeoutError as e:
    # No response, body or next event in time.
    print(f"{e.method} {e.url} timed out after {e.timeout} s")
except SdkConnectionError as e:
    # Refused, dropped, or cut off mid-body.
    print(f"{e.method} {e.url} could not connect: {e.__cause__!r}")
except AuthSchemeError as e:
    # A credential could not be applied; one failure per scheme tried.
    for failure in e.scheme_failures:
        print(f"{e.method} {e.url} unauthenticated: {failure}")
except SdkError as e:
    # A member added later.
    print(e)
except Exception as e:
    # Not a call failure: input refused before sending (ValueError), a handler you wrote raising, or a bug here.
    print(f"not a call failure: {e!r}")
    raise e
```

**Raw (`.with_raw_response`) variants: present on every operation** — the same call returns `ApiResult` instead of raising, with the same body on `Failure.error`. Of **898 operations**, **37 are Case A (typed)** and **861 are Case B (raw)**.

---

## Operations — by controller (319 pages, 898 operations)

Each links to a sub-page with one block per operation, headed by its full accessor path: the HTTP verb and route (for a mock, a raw request or a provider-side log — never reconstruct it from the method name), the sync parsed signature with its required positional parameters, each parameter's role and — where it differs — wire name, both return types, and its error case — **Case A** names the alias and the status each arm maps from, **Case B** names `RawError`. Every block also carries a **Type sources** table — every *generated* type it names, with the module that declares it. A runtime type — a file alias, a date/time or byte converter — is not listed there.

**Each block states what is specific to its operation. Everything below holds for every operation, and blocks never restate it — silence means the default applies.**

| Applies to every operation | Stated where |
| --- | --- |
| **Four spellings, one signature** — the same method name and parameters on `Client` and `AsyncClient`, each also reachable through `.with_raw_response`; the async twin is a coroutine to `await`, with the same return types and error case, and where the **Async Type** column differs, pass the type it names | Getting a client |
| **No SDK paging helper** — the call returns one response, not a `Paginator`, so the SDK never fetches a second page for you. | here; **python-configuration-resilience** § *Pagination* (how to loop pages yourself, and the page cap) |
| **Parsed raises, raw returns** — `ApiError` versus `ApiResult` | Error-handling model |
| **Case B error is always `RawError`** — also the last arm of every Case A alias, where a block's **Error arms** bullet ends in it | Error-handling model |
| **A trailing `request_options`** — keyword-only and optional, for per-call overrides such as a timeout, extra headers, `max_retries`, `status_codes_to_retry`, `log_level` or `hooks`; every signature ends with it | here (`twilio_sdk/core/request_options.py`), Retries, Logging, Hooks |
| **Each operation names its own server** — this SDK declares several, so every block carries a **Server** bullet with the server's key in `server_config=` | its block |
| **Parameter names are literal** — signatures are generated code verbatim, and everything behind the bare `*` must be passed by name | here |
| **A parameter's wire name is its Python name** — sent as-is on the path, query string, header or body, unless the block's **Params** bullet carries a wire name beside the role | here |

**The operation's behavioural prose lives on the operation itself**, as the method's docstring in the module named at the top of its page, and again in `api-reference.md` with a per-parameter description and a usage sample. Blocks here give you the contract — names, types, shapes, errors. Where an operation's *semantics* decide what you must pass, that is what the docstring settles; read it there rather than filling it in from memory.

Sub-pages chunk per `###` block: each block is self-contained given the table above, and assumes this page is loaded beside it.

| Controller | Class | Ops | Page |
| --- | --- | --- | --- |
| `client` (root) | `TwilioSdkClient` / `AsyncTwilioSdkClient` | 11 | [map/operations/client.md](map/operations/client.md) |
| `client.api20100401_account` | `Api20100401Account` / `AsyncApi20100401Account` | 4 | [map/operations/api20100401_account.md](map/operations/api20100401_account.md) |
| `client.api20100401_add_on_result` | `Api20100401AddOnResult` / `AsyncApi20100401AddOnResult` | 3 | [map/operations/api20100401_add_on_result.md](map/operations/api20100401_add_on_result.md) |
| `client.api20100401_address` | `Api20100401Address` / `AsyncApi20100401Address` | 5 | [map/operations/api20100401_address.md](map/operations/api20100401_address.md) |
| `client.api20100401_all_time` | `Api20100401AllTime` / `AsyncApi20100401AllTime` | 1 | [map/operations/api20100401_all_time.md](map/operations/api20100401_all_time.md) |
| `client.api20100401_application` | `Api20100401Application` / `AsyncApi20100401Application` | 5 | [map/operations/api20100401_application.md](map/operations/api20100401_application.md) |
| `client.api20100401_assigned_add_on` | `Api20100401AssignedAddOn` / `AsyncApi20100401AssignedAddOn` | 4 | [map/operations/api20100401_assigned_add_on.md](map/operations/api20100401_assigned_add_on.md) |
| `client.api20100401_assigned_add_on_extension` | `Api20100401AssignedAddOnExtension` / `AsyncApi20100401AssignedAddOnExtension` | 2 | [map/operations/api20100401_assigned_add_on_extension.md](map/operations/api20100401_assigned_add_on_extension.md) |
| `client.api20100401_auth_calls_credential_list_mapping` | `Api20100401AuthCallsCredentialListMapping` / `AsyncApi20100401AuthCallsCredentialListMapping` | 4 | [map/operations/api20100401_auth_calls_credential_list_mapping.md](map/operations/api20100401_auth_calls_credential_list_mapping.md) |
| `client.api20100401_auth_calls_ip_access_control_list_mapping` | `Api20100401AuthCallsIpAccessControlListMapping` / `AsyncApi20100401AuthCallsIpAccessControlListMapping` | 4 | [map/operations/api20100401_auth_calls_ip_access_control_list_mapping.md](map/operations/api20100401_auth_calls_ip_access_control_list_mapping.md) |
| `client.api20100401_auth_registrations_credential_list_mapping` | `Api20100401AuthRegistrationsCredentialListMapping` / `AsyncApi20100401AuthRegistrationsCredentialListMapping` | 4 | [map/operations/api20100401_auth_registrations_credential_list_mapping.md](map/operations/api20100401_auth_registrations_credential_list_mapping.md) |
| `client.api20100401_authorized_connect_app` | `Api20100401AuthorizedConnectApp` / `AsyncApi20100401AuthorizedConnectApp` | 2 | [map/operations/api20100401_authorized_connect_app.md](map/operations/api20100401_authorized_connect_app.md) |
| `client.api20100401_available_phone_number_country` | `Api20100401AvailablePhoneNumberCountry` / `AsyncApi20100401AvailablePhoneNumberCountry` | 2 | [map/operations/api20100401_available_phone_number_country.md](map/operations/api20100401_available_phone_number_country.md) |
| `client.api20100401_balance` | `Api20100401Balance` / `AsyncApi20100401Balance` | 1 | [map/operations/api20100401_balance.md](map/operations/api20100401_balance.md) |
| `client.api20100401_call` | `Api20100401Call` / `AsyncApi20100401Call` | 5 | [map/operations/api20100401_call.md](map/operations/api20100401_call.md) |
| `client.api20100401_call_notification` | `Api20100401CallNotification` / `AsyncApi20100401CallNotification` | 2 | [map/operations/api20100401_call_notification.md](map/operations/api20100401_call_notification.md) |
| `client.api20100401_call_recording` | `Api20100401CallRecording` / `AsyncApi20100401CallRecording` | 5 | [map/operations/api20100401_call_recording.md](map/operations/api20100401_call_recording.md) |
| `client.api20100401_call_transcription` | `Api20100401CallTranscription` / `AsyncApi20100401CallTranscription` | 2 | [map/operations/api20100401_call_transcription.md](map/operations/api20100401_call_transcription.md) |
| `client.api20100401_conference` | `Api20100401Conference` / `AsyncApi20100401Conference` | 3 | [map/operations/api20100401_conference.md](map/operations/api20100401_conference.md) |
| `client.api20100401_conference_recording` | `Api20100401ConferenceRecording` / `AsyncApi20100401ConferenceRecording` | 4 | [map/operations/api20100401_conference_recording.md](map/operations/api20100401_conference_recording.md) |
| `client.api20100401_connect_app` | `Api20100401ConnectApp` / `AsyncApi20100401ConnectApp` | 4 | [map/operations/api20100401_connect_app.md](map/operations/api20100401_connect_app.md) |
| `client.api20100401_credential` | `Api20100401Credential` / `AsyncApi20100401Credential` | 5 | [map/operations/api20100401_credential.md](map/operations/api20100401_credential.md) |
| `client.api20100401_credential_list` | `Api20100401CredentialList` / `AsyncApi20100401CredentialList` | 5 | [map/operations/api20100401_credential_list.md](map/operations/api20100401_credential_list.md) |
| `client.api20100401_credential_list_mapping` | `Api20100401CredentialListMapping` / `AsyncApi20100401CredentialListMapping` | 4 | [map/operations/api20100401_credential_list_mapping.md](map/operations/api20100401_credential_list_mapping.md) |
| `client.api20100401_daily` | `Api20100401Daily` / `AsyncApi20100401Daily` | 1 | [map/operations/api20100401_daily.md](map/operations/api20100401_daily.md) |
| `client.api20100401_data` | `Api20100401Data` / `AsyncApi20100401Data` | 1 | [map/operations/api20100401_data.md](map/operations/api20100401_data.md) |
| `client.api20100401_dependent_phone_number` | `Api20100401DependentPhoneNumber` / `AsyncApi20100401DependentPhoneNumber` | 1 | [map/operations/api20100401_dependent_phone_number.md](map/operations/api20100401_dependent_phone_number.md) |
| `client.api20100401_domain` | `Api20100401Domain` / `AsyncApi20100401Domain` | 5 | [map/operations/api20100401_domain.md](map/operations/api20100401_domain.md) |
| `client.api20100401_event` | `Api20100401Event` / `AsyncApi20100401Event` | 1 | [map/operations/api20100401_event.md](map/operations/api20100401_event.md) |
| `client.api20100401_feedback` | `Api20100401Feedback` / `AsyncApi20100401Feedback` | 1 | [map/operations/api20100401_feedback.md](map/operations/api20100401_feedback.md) |
| `client.api20100401_incoming_phone_number` | `Api20100401IncomingPhoneNumber` / `AsyncApi20100401IncomingPhoneNumber` | 5 | [map/operations/api20100401_incoming_phone_number.md](map/operations/api20100401_incoming_phone_number.md) |
| `client.api20100401_incoming_phone_number_local` | `Api20100401IncomingPhoneNumberLocal` / `AsyncApi20100401IncomingPhoneNumberLocal` | 2 | [map/operations/api20100401_incoming_phone_number_local.md](map/operations/api20100401_incoming_phone_number_local.md) |
| `client.api20100401_incoming_phone_number_mobile` | `Api20100401IncomingPhoneNumberMobile` / `AsyncApi20100401IncomingPhoneNumberMobile` | 2 | [map/operations/api20100401_incoming_phone_number_mobile.md](map/operations/api20100401_incoming_phone_number_mobile.md) |
| `client.api20100401_incoming_phone_number_toll_free` | `Api20100401IncomingPhoneNumberTollFree` / `AsyncApi20100401IncomingPhoneNumberTollFree` | 2 | [map/operations/api20100401_incoming_phone_number_toll_free.md](map/operations/api20100401_incoming_phone_number_toll_free.md) |
| `client.api20100401_ip_access_control_list` | `Api20100401IpAccessControlList` / `AsyncApi20100401IpAccessControlList` | 5 | [map/operations/api20100401_ip_access_control_list.md](map/operations/api20100401_ip_access_control_list.md) |
| `client.api20100401_ip_access_control_list_mapping` | `Api20100401IpAccessControlListMapping` / `AsyncApi20100401IpAccessControlListMapping` | 4 | [map/operations/api20100401_ip_access_control_list_mapping.md](map/operations/api20100401_ip_access_control_list_mapping.md) |
| `client.api20100401_key` | `Api20100401Key` / `AsyncApi20100401Key` | 4 | [map/operations/api20100401_key.md](map/operations/api20100401_key.md) |
| `client.api20100401_last_month` | `Api20100401LastMonth` / `AsyncApi20100401LastMonth` | 1 | [map/operations/api20100401_last_month.md](map/operations/api20100401_last_month.md) |
| `client.api20100401_local` | `Api20100401Local` / `AsyncApi20100401Local` | 1 | [map/operations/api20100401_local.md](map/operations/api20100401_local.md) |
| `client.api20100401_machine_to_machine` | `Api20100401MachineToMachine` / `AsyncApi20100401MachineToMachine` | 1 | [map/operations/api20100401_machine_to_machine.md](map/operations/api20100401_machine_to_machine.md) |
| `client.api20100401_media` | `Api20100401Media` / `AsyncApi20100401Media` | 1 | [map/operations/api20100401_media.md](map/operations/api20100401_media.md) |
| `client.api20100401_media_instance` | `Api20100401MediaInstance` / `AsyncApi20100401MediaInstance` | 2 | [map/operations/api20100401_media_instance.md](map/operations/api20100401_media_instance.md) |
| `client.api20100401_member` | `Api20100401Member` / `AsyncApi20100401Member` | 3 | [map/operations/api20100401_member.md](map/operations/api20100401_member.md) |
| `client.api20100401_message` | `Api20100401Message` / `AsyncApi20100401Message` | 5 | [map/operations/api20100401_message.md](map/operations/api20100401_message.md) |
| `client.api20100401_mobile` | `Api20100401Mobile` / `AsyncApi20100401Mobile` | 1 | [map/operations/api20100401_mobile.md](map/operations/api20100401_mobile.md) |
| `client.api20100401_monthly` | `Api20100401Monthly` / `AsyncApi20100401Monthly` | 1 | [map/operations/api20100401_monthly.md](map/operations/api20100401_monthly.md) |
| `client.api20100401_national` | `Api20100401National` / `AsyncApi20100401National` | 1 | [map/operations/api20100401_national.md](map/operations/api20100401_national.md) |
| `client.api20100401_new_key` | `Api20100401NewKey` / `AsyncApi20100401NewKey` | 1 | [map/operations/api20100401_new_key.md](map/operations/api20100401_new_key.md) |
| `client.api20100401_new_signing_key` | `Api20100401NewSigningKey` / `AsyncApi20100401NewSigningKey` | 1 | [map/operations/api20100401_new_signing_key.md](map/operations/api20100401_new_signing_key.md) |
| `client.api20100401_notification` | `Api20100401Notification` / `AsyncApi20100401Notification` | 2 | [map/operations/api20100401_notification.md](map/operations/api20100401_notification.md) |
| `client.api20100401_outgoing_caller_id` | `Api20100401OutgoingCallerId` / `AsyncApi20100401OutgoingCallerId` | 4 | [map/operations/api20100401_outgoing_caller_id.md](map/operations/api20100401_outgoing_caller_id.md) |
| `client.api20100401_participant` | `Api20100401Participant` / `AsyncApi20100401Participant` | 5 | [map/operations/api20100401_participant.md](map/operations/api20100401_participant.md) |
| `client.api20100401_payload` | `Api20100401Payload` / `AsyncApi20100401Payload` | 3 | [map/operations/api20100401_payload.md](map/operations/api20100401_payload.md) |
| `client.api20100401_payment` | `Api20100401Payment` / `AsyncApi20100401Payment` | 2 | [map/operations/api20100401_payment.md](map/operations/api20100401_payment.md) |
| `client.api20100401_queue` | `Api20100401Queue` / `AsyncApi20100401Queue` | 5 | [map/operations/api20100401_queue.md](map/operations/api20100401_queue.md) |
| `client.api20100401_record` | `Api20100401Record` / `AsyncApi20100401Record` | 1 | [map/operations/api20100401_record.md](map/operations/api20100401_record.md) |
| `client.api20100401_recording` | `Api20100401Recording` / `AsyncApi20100401Recording` | 3 | [map/operations/api20100401_recording.md](map/operations/api20100401_recording.md) |
| `client.api20100401_recording_transcription` | `Api20100401RecordingTranscription` / `AsyncApi20100401RecordingTranscription` | 3 | [map/operations/api20100401_recording_transcription.md](map/operations/api20100401_recording_transcription.md) |
| `client.api20100401_shared_cost` | `Api20100401SharedCost` / `AsyncApi20100401SharedCost` | 1 | [map/operations/api20100401_shared_cost.md](map/operations/api20100401_shared_cost.md) |
| `client.api20100401_short_code` | `Api20100401ShortCode` / `AsyncApi20100401ShortCode` | 3 | [map/operations/api20100401_short_code.md](map/operations/api20100401_short_code.md) |
| `client.api20100401_signing_key` | `Api20100401SigningKey` / `AsyncApi20100401SigningKey` | 4 | [map/operations/api20100401_signing_key.md](map/operations/api20100401_signing_key.md) |
| `client.api20100401_sip_ip_address` | `Api20100401SipIpAddress` / `AsyncApi20100401SipIpAddress` | 5 | [map/operations/api20100401_sip_ip_address.md](map/operations/api20100401_sip_ip_address.md) |
| `client.api20100401_siprec` | `Api20100401Siprec` / `AsyncApi20100401Siprec` | 2 | [map/operations/api20100401_siprec.md](map/operations/api20100401_siprec.md) |
| `client.api20100401_stream` | `Api20100401Stream` / `AsyncApi20100401Stream` | 2 | [map/operations/api20100401_stream.md](map/operations/api20100401_stream.md) |
| `client.api20100401_this_month` | `Api20100401ThisMonth` / `AsyncApi20100401ThisMonth` | 1 | [map/operations/api20100401_this_month.md](map/operations/api20100401_this_month.md) |
| `client.api20100401_today` | `Api20100401Today` / `AsyncApi20100401Today` | 1 | [map/operations/api20100401_today.md](map/operations/api20100401_today.md) |
| `client.api20100401_token` | `Api20100401Token` / `AsyncApi20100401Token` | 1 | [map/operations/api20100401_token.md](map/operations/api20100401_token.md) |
| `client.api20100401_toll_free` | `Api20100401TollFree` / `AsyncApi20100401TollFree` | 1 | [map/operations/api20100401_toll_free.md](map/operations/api20100401_toll_free.md) |
| `client.api20100401_transcription` | `Api20100401Transcription` / `AsyncApi20100401Transcription` | 3 | [map/operations/api20100401_transcription.md](map/operations/api20100401_transcription.md) |
| `client.api20100401_trigger` | `Api20100401Trigger` / `AsyncApi20100401Trigger` | 5 | [map/operations/api20100401_trigger.md](map/operations/api20100401_trigger.md) |
| `client.api20100401_user_defined_message` | `Api20100401UserDefinedMessage` / `AsyncApi20100401UserDefinedMessage` | 1 | [map/operations/api20100401_user_defined_message.md](map/operations/api20100401_user_defined_message.md) |
| `client.api20100401_user_defined_message_subscription` | `Api20100401UserDefinedMessageSubscription` / `AsyncApi20100401UserDefinedMessageSubscription` | 2 | [map/operations/api20100401_user_defined_message_subscription.md](map/operations/api20100401_user_defined_message_subscription.md) |
| `client.api20100401_validation_request` | `Api20100401ValidationRequest` / `AsyncApi20100401ValidationRequest` | 1 | [map/operations/api20100401_validation_request.md](map/operations/api20100401_validation_request.md) |
| `client.api20100401_voip` | `Api20100401Voip` / `AsyncApi20100401Voip` | 1 | [map/operations/api20100401_voip.md](map/operations/api20100401_voip.md) |
| `client.api20100401_yearly` | `Api20100401Yearly` / `AsyncApi20100401Yearly` | 1 | [map/operations/api20100401_yearly.md](map/operations/api20100401_yearly.md) |
| `client.api20100401_yesterday` | `Api20100401Yesterday` / `AsyncApi20100401Yesterday` | 1 | [map/operations/api20100401_yesterday.md](map/operations/api20100401_yesterday.md) |
| `client.content_v2_content` | `ContentV2Content` / `AsyncContentV2Content` | 1 | [map/operations/content_v2_content.md](map/operations/content_v2_content.md) |
| `client.content_v2_content_and_approvals` | `ContentV2ContentAndApprovals` / `AsyncContentV2ContentAndApprovals` | 1 | [map/operations/content_v2_content_and_approvals.md](map/operations/content_v2_content_and_approvals.md) |
| `client.contentv1_approval_create` | `Contentv1ApprovalCreate` / `AsyncContentv1ApprovalCreate` | 1 | [map/operations/contentv1_approval_create.md](map/operations/contentv1_approval_create.md) |
| `client.contentv1_approval_fetch` | `Contentv1ApprovalFetch` / `AsyncContentv1ApprovalFetch` | 1 | [map/operations/contentv1_approval_fetch.md](map/operations/contentv1_approval_fetch.md) |
| `client.contentv1_content_api` | `Contentv1ContentApi` / `AsyncContentv1ContentApi` | 5 | [map/operations/contentv1_content_api.md](map/operations/contentv1_content_api.md) |
| `client.contentv1_content_and_approvals_api` | `Contentv1ContentAndApprovalsApi` / `AsyncContentv1ContentAndApprovalsApi` | 1 | [map/operations/contentv1_content_and_approvals_api.md](map/operations/contentv1_content_and_approvals_api.md) |
| `client.contentv1_legacy_content_api` | `Contentv1LegacyContentApi` / `AsyncContentv1LegacyContentApi` | 1 | [map/operations/contentv1_legacy_content_api.md](map/operations/contentv1_legacy_content_api.md) |
| `client.conversations_v1_address_configuration` | `ConversationsV1AddressConfiguration` / `AsyncConversationsV1AddressConfiguration` | 5 | [map/operations/conversations_v1_address_configuration.md](map/operations/conversations_v1_address_configuration.md) |
| `client.conversations_v1_binding` | `ConversationsV1Binding` / `AsyncConversationsV1Binding` | 3 | [map/operations/conversations_v1_binding.md](map/operations/conversations_v1_binding.md) |
| `client.conversations_v1_configuration_api` | `ConversationsV1ConfigurationApi` / `AsyncConversationsV1ConfigurationApi` | 4 | [map/operations/conversations_v1_configuration_api.md](map/operations/conversations_v1_configuration_api.md) |
| `client.conversations_v1_conversation_api` | `ConversationsV1ConversationApi` / `AsyncConversationsV1ConversationApi` | 10 | [map/operations/conversations_v1_conversation_api.md](map/operations/conversations_v1_conversation_api.md) |
| `client.conversations_v1_conversation_with_participants_api` | `ConversationsV1ConversationWithParticipantsApi` / `AsyncConversationsV1ConversationWithParticipantsApi` | 2 | [map/operations/conversations_v1_conversation_with_participants_api.md](map/operations/conversations_v1_conversation_with_participants_api.md) |
| `client.conversations_v1_credential_api` | `ConversationsV1CredentialApi` / `AsyncConversationsV1CredentialApi` | 5 | [map/operations/conversations_v1_credential_api.md](map/operations/conversations_v1_credential_api.md) |
| `client.conversations_v1_delivery_receipt` | `ConversationsV1DeliveryReceipt` / `AsyncConversationsV1DeliveryReceipt` | 4 | [map/operations/conversations_v1_delivery_receipt.md](map/operations/conversations_v1_delivery_receipt.md) |
| `client.conversations_v1_message` | `ConversationsV1Message` / `AsyncConversationsV1Message` | 10 | [map/operations/conversations_v1_message.md](map/operations/conversations_v1_message.md) |
| `client.conversations_v1_notification` | `ConversationsV1Notification` / `AsyncConversationsV1Notification` | 2 | [map/operations/conversations_v1_notification.md](map/operations/conversations_v1_notification.md) |
| `client.conversations_v1_participant` | `ConversationsV1Participant` / `AsyncConversationsV1Participant` | 10 | [map/operations/conversations_v1_participant.md](map/operations/conversations_v1_participant.md) |
| `client.conversations_v1_participant_conversation_api` | `ConversationsV1ParticipantConversationApi` / `AsyncConversationsV1ParticipantConversationApi` | 2 | [map/operations/conversations_v1_participant_conversation_api.md](map/operations/conversations_v1_participant_conversation_api.md) |
| `client.conversations_v1_role_api` | `ConversationsV1RoleApi` / `AsyncConversationsV1RoleApi` | 10 | [map/operations/conversations_v1_role_api.md](map/operations/conversations_v1_role_api.md) |
| `client.conversations_v1_service_api` | `ConversationsV1ServiceApi` / `AsyncConversationsV1ServiceApi` | 4 | [map/operations/conversations_v1_service_api.md](map/operations/conversations_v1_service_api.md) |
| `client.conversations_v1_user_api` | `ConversationsV1UserApi` / `AsyncConversationsV1UserApi` | 10 | [map/operations/conversations_v1_user_api.md](map/operations/conversations_v1_user_api.md) |
| `client.conversations_v1_user_conversation` | `ConversationsV1UserConversation` / `AsyncConversationsV1UserConversation` | 8 | [map/operations/conversations_v1_user_conversation.md](map/operations/conversations_v1_user_conversation.md) |
| `client.conversations_v1_webhook` | `ConversationsV1Webhook` / `AsyncConversationsV1Webhook` | 14 | [map/operations/conversations_v1_webhook.md](map/operations/conversations_v1_webhook.md) |
| `client.conversations_v2_action_api` | `ConversationsV2ActionApi` / `AsyncConversationsV2ActionApi` | 2 | [map/operations/conversations_v2_action_api.md](map/operations/conversations_v2_action_api.md) |
| `client.conversations_v2_communication_api` | `ConversationsV2CommunicationApi` / `AsyncConversationsV2CommunicationApi` | 3 | [map/operations/conversations_v2_communication_api.md](map/operations/conversations_v2_communication_api.md) |
| `client.conversations_v2_configuration_api` | `ConversationsV2ConfigurationApi` / `AsyncConversationsV2ConfigurationApi` | 5 | [map/operations/conversations_v2_configuration_api.md](map/operations/conversations_v2_configuration_api.md) |
| `client.conversations_v2_conversation_api` | `ConversationsV2ConversationApi` / `AsyncConversationsV2ConversationApi` | 6 | [map/operations/conversations_v2_conversation_api.md](map/operations/conversations_v2_conversation_api.md) |
| `client.conversations_v2_operation` | `ConversationsV2Operation` / `AsyncConversationsV2Operation` | 1 | [map/operations/conversations_v2_operation.md](map/operations/conversations_v2_operation.md) |
| `client.conversations_v2_participant_api` | `ConversationsV2ParticipantApi` / `AsyncConversationsV2ParticipantApi` | 4 | [map/operations/conversations_v2_participant_api.md](map/operations/conversations_v2_participant_api.md) |
| `client.flex_v1_assessments` | `FlexV1Assessments` / `AsyncFlexV1Assessments` | 3 | [map/operations/flex_v1_assessments.md](map/operations/flex_v1_assessments.md) |
| `client.flex_v1_channel_api` | `FlexV1ChannelApi` / `AsyncFlexV1ChannelApi` | 4 | [map/operations/flex_v1_channel_api.md](map/operations/flex_v1_channel_api.md) |
| `client.flex_v1_configuration_api` | `FlexV1ConfigurationApi` / `AsyncFlexV1ConfigurationApi` | 2 | [map/operations/flex_v1_configuration_api.md](map/operations/flex_v1_configuration_api.md) |
| `client.flex_v1_configured_plugin` | `FlexV1ConfiguredPlugin` / `AsyncFlexV1ConfiguredPlugin` | 2 | [map/operations/flex_v1_configured_plugin.md](map/operations/flex_v1_configured_plugin.md) |
| `client.flex_v1_flex_flow_api` | `FlexV1FlexFlowApi` / `AsyncFlexV1FlexFlowApi` | 5 | [map/operations/flex_v1_flex_flow_api.md](map/operations/flex_v1_flex_flow_api.md) |
| `client.flex_v1_insights_assessments_comment_api` | `FlexV1InsightsAssessmentsCommentApi` / `AsyncFlexV1InsightsAssessmentsCommentApi` | 2 | [map/operations/flex_v1_insights_assessments_comment_api.md](map/operations/flex_v1_insights_assessments_comment_api.md) |
| `client.flex_v1_insights_conversations_api` | `FlexV1InsightsConversationsApi` / `AsyncFlexV1InsightsConversationsApi` | 1 | [map/operations/flex_v1_insights_conversations_api.md](map/operations/flex_v1_insights_conversations_api.md) |
| `client.flex_v1_insights_questionnaires_api` | `FlexV1InsightsQuestionnairesApi` / `AsyncFlexV1InsightsQuestionnairesApi` | 5 | [map/operations/flex_v1_insights_questionnaires_api.md](map/operations/flex_v1_insights_questionnaires_api.md) |
| `client.flex_v1_insights_questionnaires_category_api` | `FlexV1InsightsQuestionnairesCategoryApi` / `AsyncFlexV1InsightsQuestionnairesCategoryApi` | 4 | [map/operations/flex_v1_insights_questionnaires_category_api.md](map/operations/flex_v1_insights_questionnaires_category_api.md) |
| `client.flex_v1_insights_questionnaires_question_api` | `FlexV1InsightsQuestionnairesQuestionApi` / `AsyncFlexV1InsightsQuestionnairesQuestionApi` | 4 | [map/operations/flex_v1_insights_questionnaires_question_api.md](map/operations/flex_v1_insights_questionnaires_question_api.md) |
| `client.flex_v1_insights_segments_api` | `FlexV1InsightsSegmentsApi` / `AsyncFlexV1InsightsSegmentsApi` | 1 | [map/operations/flex_v1_insights_segments_api.md](map/operations/flex_v1_insights_segments_api.md) |
| `client.flex_v1_insights_session_api` | `FlexV1InsightsSessionApi` / `AsyncFlexV1InsightsSessionApi` | 1 | [map/operations/flex_v1_insights_session_api.md](map/operations/flex_v1_insights_session_api.md) |
| `client.flex_v1_insights_settings_answer_sets_api` | `FlexV1InsightsSettingsAnswerSetsApi` / `AsyncFlexV1InsightsSettingsAnswerSetsApi` | 1 | [map/operations/flex_v1_insights_settings_answer_sets_api.md](map/operations/flex_v1_insights_settings_answer_sets_api.md) |
| `client.flex_v1_insights_settings_comment_api` | `FlexV1InsightsSettingsCommentApi` / `AsyncFlexV1InsightsSettingsCommentApi` | 1 | [map/operations/flex_v1_insights_settings_comment_api.md](map/operations/flex_v1_insights_settings_comment_api.md) |
| `client.flex_v1_insights_user_roles_api` | `FlexV1InsightsUserRolesApi` / `AsyncFlexV1InsightsUserRolesApi` | 1 | [map/operations/flex_v1_insights_user_roles_api.md](map/operations/flex_v1_insights_user_roles_api.md) |
| `client.flex_v1_interaction_api` | `FlexV1InteractionApi` / `AsyncFlexV1InteractionApi` | 3 | [map/operations/flex_v1_interaction_api.md](map/operations/flex_v1_interaction_api.md) |
| `client.flex_v1_interaction_channel` | `FlexV1InteractionChannel` / `AsyncFlexV1InteractionChannel` | 3 | [map/operations/flex_v1_interaction_channel.md](map/operations/flex_v1_interaction_channel.md) |
| `client.flex_v1_interaction_channel_invite` | `FlexV1InteractionChannelInvite` / `AsyncFlexV1InteractionChannelInvite` | 2 | [map/operations/flex_v1_interaction_channel_invite.md](map/operations/flex_v1_interaction_channel_invite.md) |
| `client.flex_v1_interaction_channel_participant` | `FlexV1InteractionChannelParticipant` / `AsyncFlexV1InteractionChannelParticipant` | 3 | [map/operations/flex_v1_interaction_channel_participant.md](map/operations/flex_v1_interaction_channel_participant.md) |
| `client.flex_v1_interaction_transfer` | `FlexV1InteractionTransfer` / `AsyncFlexV1InteractionTransfer` | 3 | [map/operations/flex_v1_interaction_transfer.md](map/operations/flex_v1_interaction_transfer.md) |
| `client.flex_v1_plugin_api` | `FlexV1PluginApi` / `AsyncFlexV1PluginApi` | 4 | [map/operations/flex_v1_plugin_api.md](map/operations/flex_v1_plugin_api.md) |
| `client.flex_v1_plugin_archive_api` | `FlexV1PluginArchiveApi` / `AsyncFlexV1PluginArchiveApi` | 1 | [map/operations/flex_v1_plugin_archive_api.md](map/operations/flex_v1_plugin_archive_api.md) |
| `client.flex_v1_plugin_configuration_api` | `FlexV1PluginConfigurationApi` / `AsyncFlexV1PluginConfigurationApi` | 3 | [map/operations/flex_v1_plugin_configuration_api.md](map/operations/flex_v1_plugin_configuration_api.md) |
| `client.flex_v1_plugin_configuration_archive_api` | `FlexV1PluginConfigurationArchiveApi` / `AsyncFlexV1PluginConfigurationArchiveApi` | 1 | [map/operations/flex_v1_plugin_configuration_archive_api.md](map/operations/flex_v1_plugin_configuration_archive_api.md) |
| `client.flex_v1_plugin_release_api` | `FlexV1PluginReleaseApi` / `AsyncFlexV1PluginReleaseApi` | 3 | [map/operations/flex_v1_plugin_release_api.md](map/operations/flex_v1_plugin_release_api.md) |
| `client.flex_v1_plugin_version_archive_api` | `FlexV1PluginVersionArchiveApi` / `AsyncFlexV1PluginVersionArchiveApi` | 1 | [map/operations/flex_v1_plugin_version_archive_api.md](map/operations/flex_v1_plugin_version_archive_api.md) |
| `client.flex_v1_plugin_versions` | `FlexV1PluginVersions` / `AsyncFlexV1PluginVersions` | 3 | [map/operations/flex_v1_plugin_versions.md](map/operations/flex_v1_plugin_versions.md) |
| `client.flex_v1_provisioning_status_api` | `FlexV1ProvisioningStatusApi` / `AsyncFlexV1ProvisioningStatusApi` | 1 | [map/operations/flex_v1_provisioning_status_api.md](map/operations/flex_v1_provisioning_status_api.md) |
| `client.flex_v1_web_channel_api` | `FlexV1WebChannelApi` / `AsyncFlexV1WebChannelApi` | 5 | [map/operations/flex_v1_web_channel_api.md](map/operations/flex_v1_web_channel_api.md) |
| `client.flex_v2_flex_user_api` | `FlexV2FlexUserApi` / `AsyncFlexV2FlexUserApi` | 2 | [map/operations/flex_v2_flex_user_api.md](map/operations/flex_v2_flex_user_api.md) |
| `client.flex_v2_web_channels` | `FlexV2WebChannels` / `AsyncFlexV2WebChannels` | 1 | [map/operations/flex_v2_web_channels.md](map/operations/flex_v2_web_channels.md) |
| `client.insights_v1_annotation` | `InsightsV1Annotation` / `AsyncInsightsV1Annotation` | 2 | [map/operations/insights_v1_annotation.md](map/operations/insights_v1_annotation.md) |
| `client.insights_v1_call_api` | `InsightsV1CallApi` / `AsyncInsightsV1CallApi` | 1 | [map/operations/insights_v1_call_api.md](map/operations/insights_v1_call_api.md) |
| `client.insights_v1_call_summaries_api` | `InsightsV1CallSummariesApi` / `AsyncInsightsV1CallSummariesApi` | 1 | [map/operations/insights_v1_call_summaries_api.md](map/operations/insights_v1_call_summaries_api.md) |
| `client.insights_v1_call_summary_api` | `InsightsV1CallSummaryApi` / `AsyncInsightsV1CallSummaryApi` | 1 | [map/operations/insights_v1_call_summary_api.md](map/operations/insights_v1_call_summary_api.md) |
| `client.insights_v1_conference_api` | `InsightsV1ConferenceApi` / `AsyncInsightsV1ConferenceApi` | 2 | [map/operations/insights_v1_conference_api.md](map/operations/insights_v1_conference_api.md) |
| `client.insights_v1_conference_participant` | `InsightsV1ConferenceParticipant` / `AsyncInsightsV1ConferenceParticipant` | 2 | [map/operations/insights_v1_conference_participant.md](map/operations/insights_v1_conference_participant.md) |
| `client.insights_v1_create_account_report` | `InsightsV1CreateAccountReport` / `AsyncInsightsV1CreateAccountReport` | 1 | [map/operations/insights_v1_create_account_report.md](map/operations/insights_v1_create_account_report.md) |
| `client.insights_v1_create_inbound_phone_numbers_report` | `InsightsV1CreateInboundPhoneNumbersReport` / `AsyncInsightsV1CreateInboundPhoneNumbersReport` | 1 | [map/operations/insights_v1_create_inbound_phone_numbers_report.md](map/operations/insights_v1_create_inbound_phone_numbers_report.md) |
| `client.insights_v1_create_outbound_phone_numbers_report` | `InsightsV1CreateOutboundPhoneNumbersReport` / `AsyncInsightsV1CreateOutboundPhoneNumbersReport` | 1 | [map/operations/insights_v1_create_outbound_phone_numbers_report.md](map/operations/insights_v1_create_outbound_phone_numbers_report.md) |
| `client.insights_v1_event` | `InsightsV1Event` / `AsyncInsightsV1Event` | 1 | [map/operations/insights_v1_event.md](map/operations/insights_v1_event.md) |
| `client.insights_v1_get_account_report` | `InsightsV1GetAccountReport` / `AsyncInsightsV1GetAccountReport` | 1 | [map/operations/insights_v1_get_account_report.md](map/operations/insights_v1_get_account_report.md) |
| `client.insights_v1_get_inbound_phone_numbers_report` | `InsightsV1GetInboundPhoneNumbersReport` / `AsyncInsightsV1GetInboundPhoneNumbersReport` | 1 | [map/operations/insights_v1_get_inbound_phone_numbers_report.md](map/operations/insights_v1_get_inbound_phone_numbers_report.md) |
| `client.insights_v1_get_outbound_phone_numbers_report` | `InsightsV1GetOutboundPhoneNumbersReport` / `AsyncInsightsV1GetOutboundPhoneNumbersReport` | 1 | [map/operations/insights_v1_get_outbound_phone_numbers_report.md](map/operations/insights_v1_get_outbound_phone_numbers_report.md) |
| `client.insights_v1_metric` | `InsightsV1Metric` / `AsyncInsightsV1Metric` | 1 | [map/operations/insights_v1_metric.md](map/operations/insights_v1_metric.md) |
| `client.insights_v1_participant` | `InsightsV1Participant` / `AsyncInsightsV1Participant` | 2 | [map/operations/insights_v1_participant.md](map/operations/insights_v1_participant.md) |
| `client.insights_v1_room` | `InsightsV1Room` / `AsyncInsightsV1Room` | 2 | [map/operations/insights_v1_room.md](map/operations/insights_v1_room.md) |
| `client.insights_v1_setting` | `InsightsV1Setting` / `AsyncInsightsV1Setting` | 2 | [map/operations/insights_v1_setting.md](map/operations/insights_v1_setting.md) |
| `client.lookups_v1_phone_number_api` | `LookupsV1PhoneNumberApi` / `AsyncLookupsV1PhoneNumberApi` | 1 | [map/operations/lookups_v1_phone_number_api.md](map/operations/lookups_v1_phone_number_api.md) |
| `client.lookups_v2_phone_number` | `LookupsV2PhoneNumber` / `AsyncLookupsV2PhoneNumber` | 1 | [map/operations/lookups_v2_phone_number.md](map/operations/lookups_v2_phone_number.md) |
| `client.messaging_v1_alpha_sender` | `MessagingV1AlphaSender` / `AsyncMessagingV1AlphaSender` | 4 | [map/operations/messaging_v1_alpha_sender.md](map/operations/messaging_v1_alpha_sender.md) |
| `client.messaging_v1_brand_registration` | `MessagingV1BrandRegistration` / `AsyncMessagingV1BrandRegistration` | 4 | [map/operations/messaging_v1_brand_registration.md](map/operations/messaging_v1_brand_registration.md) |
| `client.messaging_v1_brand_registration_otp` | `MessagingV1BrandRegistrationOtp` / `AsyncMessagingV1BrandRegistrationOtp` | 1 | [map/operations/messaging_v1_brand_registration_otp.md](map/operations/messaging_v1_brand_registration_otp.md) |
| `client.messaging_v1_brand_vetting` | `MessagingV1BrandVetting` / `AsyncMessagingV1BrandVetting` | 3 | [map/operations/messaging_v1_brand_vetting.md](map/operations/messaging_v1_brand_vetting.md) |
| `client.messaging_v1_channel_sender` | `MessagingV1ChannelSender` / `AsyncMessagingV1ChannelSender` | 4 | [map/operations/messaging_v1_channel_sender.md](map/operations/messaging_v1_channel_sender.md) |
| `client.messaging_v1_deactivations` | `MessagingV1Deactivations` / `AsyncMessagingV1Deactivations` | 1 | [map/operations/messaging_v1_deactivations.md](map/operations/messaging_v1_deactivations.md) |
| `client.messaging_v1_destination_alpha_sender` | `MessagingV1DestinationAlphaSender` / `AsyncMessagingV1DestinationAlphaSender` | 4 | [map/operations/messaging_v1_destination_alpha_sender.md](map/operations/messaging_v1_destination_alpha_sender.md) |
| `client.messaging_v1_domain_certs` | `MessagingV1DomainCerts` / `AsyncMessagingV1DomainCerts` | 3 | [map/operations/messaging_v1_domain_certs.md](map/operations/messaging_v1_domain_certs.md) |
| `client.messaging_v1_domain_config_api` | `MessagingV1DomainConfigApi` / `AsyncMessagingV1DomainConfigApi` | 2 | [map/operations/messaging_v1_domain_config_api.md](map/operations/messaging_v1_domain_config_api.md) |
| `client.messaging_v1_domain_config_messaging_service_api` | `MessagingV1DomainConfigMessagingServiceApi` / `AsyncMessagingV1DomainConfigMessagingServiceApi` | 1 | [map/operations/messaging_v1_domain_config_messaging_service_api.md](map/operations/messaging_v1_domain_config_messaging_service_api.md) |
| `client.messaging_v1_domain_validate_dns` | `MessagingV1DomainValidateDns` / `AsyncMessagingV1DomainValidateDns` | 1 | [map/operations/messaging_v1_domain_validate_dns.md](map/operations/messaging_v1_domain_validate_dns.md) |
| `client.messaging_v1_external_campaign_api` | `MessagingV1ExternalCampaignApi` / `AsyncMessagingV1ExternalCampaignApi` | 1 | [map/operations/messaging_v1_external_campaign_api.md](map/operations/messaging_v1_external_campaign_api.md) |
| `client.messaging_v1_linkshortening_messaging_service_api` | `MessagingV1LinkshorteningMessagingServiceApi` / `AsyncMessagingV1LinkshorteningMessagingServiceApi` | 2 | [map/operations/messaging_v1_linkshortening_messaging_service_api.md](map/operations/messaging_v1_linkshortening_messaging_service_api.md) |
| `client.messaging_v1_linkshortening_messaging_service_domain_association_api` | `MessagingV1LinkshorteningMessagingServiceDomainAssociationApi` / `AsyncMessagingV1LinkshorteningMessagingServiceDomainAssociationApi` | 1 | [map/operations/messaging_v1_linkshortening_messaging_service_domain_association_api.md](map/operations/messaging_v1_linkshortening_messaging_service_domain_association_api.md) |
| `client.messaging_v1_phone_number` | `MessagingV1PhoneNumber` / `AsyncMessagingV1PhoneNumber` | 4 | [map/operations/messaging_v1_phone_number.md](map/operations/messaging_v1_phone_number.md) |
| `client.messaging_v1_request_managed_cert_api` | `MessagingV1RequestManagedCertApi` / `AsyncMessagingV1RequestManagedCertApi` | 1 | [map/operations/messaging_v1_request_managed_cert_api.md](map/operations/messaging_v1_request_managed_cert_api.md) |
| `client.messaging_v1_service_api` | `MessagingV1ServiceApi` / `AsyncMessagingV1ServiceApi` | 5 | [map/operations/messaging_v1_service_api.md](map/operations/messaging_v1_service_api.md) |
| `client.messaging_v1_short_code` | `MessagingV1ShortCode` / `AsyncMessagingV1ShortCode` | 4 | [map/operations/messaging_v1_short_code.md](map/operations/messaging_v1_short_code.md) |
| `client.messaging_v1_tollfree_verification_api` | `MessagingV1TollfreeVerificationApi` / `AsyncMessagingV1TollfreeVerificationApi` | 5 | [map/operations/messaging_v1_tollfree_verification_api.md](map/operations/messaging_v1_tollfree_verification_api.md) |
| `client.messaging_v1_us_app_to_person` | `MessagingV1UsAppToPerson` / `AsyncMessagingV1UsAppToPerson` | 5 | [map/operations/messaging_v1_us_app_to_person.md](map/operations/messaging_v1_us_app_to_person.md) |
| `client.messaging_v1_us_app_to_person_usecase` | `MessagingV1UsAppToPersonUsecase` / `AsyncMessagingV1UsAppToPersonUsecase` | 1 | [map/operations/messaging_v1_us_app_to_person_usecase.md](map/operations/messaging_v1_us_app_to_person_usecase.md) |
| `client.messaging_v1_usecase_api` | `MessagingV1UsecaseApi` / `AsyncMessagingV1UsecaseApi` | 1 | [map/operations/messaging_v1_usecase_api.md](map/operations/messaging_v1_usecase_api.md) |
| `client.messaging_v2_channels_sender` | `MessagingV2ChannelsSender` / `AsyncMessagingV2ChannelsSender` | 5 | [map/operations/messaging_v2_channels_sender.md](map/operations/messaging_v2_channels_sender.md) |
| `client.messaging_v2_domain_certs` | `MessagingV2DomainCerts` / `AsyncMessagingV2DomainCerts` | 1 | [map/operations/messaging_v2_domain_certs.md](map/operations/messaging_v2_domain_certs.md) |
| `client.messaging_v2_typing_indicator` | `MessagingV2TypingIndicator` / `AsyncMessagingV2TypingIndicator` | 1 | [map/operations/messaging_v2_typing_indicator.md](map/operations/messaging_v2_typing_indicator.md) |
| `client.messaging_v3_typing_indicator` | `MessagingV3TypingIndicator` / `AsyncMessagingV3TypingIndicator` | 1 | [map/operations/messaging_v3_typing_indicator.md](map/operations/messaging_v3_typing_indicator.md) |
| `client.numbers_v1_bulk_eligibility_api` | `NumbersV1BulkEligibilityApi` / `AsyncNumbersV1BulkEligibilityApi` | 2 | [map/operations/numbers_v1_bulk_eligibility_api.md](map/operations/numbers_v1_bulk_eligibility_api.md) |
| `client.numbers_v1_eligibility_api` | `NumbersV1EligibilityApi` / `AsyncNumbersV1EligibilityApi` | 1 | [map/operations/numbers_v1_eligibility_api.md](map/operations/numbers_v1_eligibility_api.md) |
| `client.numbers_v1_porting_port_in_api` | `NumbersV1PortingPortInApi` / `AsyncNumbersV1PortingPortInApi` | 4 | [map/operations/numbers_v1_porting_port_in_api.md](map/operations/numbers_v1_porting_port_in_api.md) |
| `client.numbers_v1_porting_port_in_phone_number_api` | `NumbersV1PortingPortInPhoneNumberApi` / `AsyncNumbersV1PortingPortInPhoneNumberApi` | 2 | [map/operations/numbers_v1_porting_port_in_phone_number_api.md](map/operations/numbers_v1_porting_port_in_phone_number_api.md) |
| `client.numbers_v1_porting_portability_api` | `NumbersV1PortingPortabilityApi` / `AsyncNumbersV1PortingPortabilityApi` | 1 | [map/operations/numbers_v1_porting_portability_api.md](map/operations/numbers_v1_porting_portability_api.md) |
| `client.numbers_v1_porting_webhook_configuration_api` | `NumbersV1PortingWebhookConfigurationApi` / `AsyncNumbersV1PortingWebhookConfigurationApi` | 1 | [map/operations/numbers_v1_porting_webhook_configuration_api.md](map/operations/numbers_v1_porting_webhook_configuration_api.md) |
| `client.numbers_v1_porting_webhook_configuration_delete_api` | `NumbersV1PortingWebhookConfigurationDeleteApi` / `AsyncNumbersV1PortingWebhookConfigurationDeleteApi` | 1 | [map/operations/numbers_v1_porting_webhook_configuration_delete_api.md](map/operations/numbers_v1_porting_webhook_configuration_delete_api.md) |
| `client.numbers_v1_porting_webhook_configuration_fetch_api` | `NumbersV1PortingWebhookConfigurationFetchApi` / `AsyncNumbersV1PortingWebhookConfigurationFetchApi` | 1 | [map/operations/numbers_v1_porting_webhook_configuration_fetch_api.md](map/operations/numbers_v1_porting_webhook_configuration_fetch_api.md) |
| `client.numbers_v1_sender_id_registration` | `NumbersV1SenderIdRegistration` / `AsyncNumbersV1SenderIdRegistration` | 1 | [map/operations/numbers_v1_sender_id_registration.md](map/operations/numbers_v1_sender_id_registration.md) |
| `client.numbers_v1_sender_id_registration_embedded_session` | `NumbersV1SenderIdRegistrationEmbeddedSession` / `AsyncNumbersV1SenderIdRegistrationEmbeddedSession` | 1 | [map/operations/numbers_v1_sender_id_registration_embedded_session.md](map/operations/numbers_v1_sender_id_registration_embedded_session.md) |
| `client.numbers_v1_signing_request_configuration_api` | `NumbersV1SigningRequestConfigurationApi` / `AsyncNumbersV1SigningRequestConfigurationApi` | 2 | [map/operations/numbers_v1_signing_request_configuration_api.md](map/operations/numbers_v1_signing_request_configuration_api.md) |
| `client.numbers_v2_authorization_document_api` | `NumbersV2AuthorizationDocumentApi` / `AsyncNumbersV2AuthorizationDocumentApi` | 4 | [map/operations/numbers_v2_authorization_document_api.md](map/operations/numbers_v2_authorization_document_api.md) |
| `client.numbers_v2_bulk_hosted_number_order_api` | `NumbersV2BulkHostedNumberOrderApi` / `AsyncNumbersV2BulkHostedNumberOrderApi` | 2 | [map/operations/numbers_v2_bulk_hosted_number_order_api.md](map/operations/numbers_v2_bulk_hosted_number_order_api.md) |
| `client.numbers_v2_bundle` | `NumbersV2Bundle` / `AsyncNumbersV2Bundle` | 5 | [map/operations/numbers_v2_bundle.md](map/operations/numbers_v2_bundle.md) |
| `client.numbers_v2_bundle_clone_api` | `NumbersV2BundleCloneApi` / `AsyncNumbersV2BundleCloneApi` | 1 | [map/operations/numbers_v2_bundle_clone_api.md](map/operations/numbers_v2_bundle_clone_api.md) |
| `client.numbers_v2_bundle_copy` | `NumbersV2BundleCopy` / `AsyncNumbersV2BundleCopy` | 2 | [map/operations/numbers_v2_bundle_copy.md](map/operations/numbers_v2_bundle_copy.md) |
| `client.numbers_v2_dependent_hosted_number_order` | `NumbersV2DependentHostedNumberOrder` / `AsyncNumbersV2DependentHostedNumberOrder` | 1 | [map/operations/numbers_v2_dependent_hosted_number_order.md](map/operations/numbers_v2_dependent_hosted_number_order.md) |
| `client.numbers_v2_end_user` | `NumbersV2EndUser` / `AsyncNumbersV2EndUser` | 5 | [map/operations/numbers_v2_end_user.md](map/operations/numbers_v2_end_user.md) |
| `client.numbers_v2_end_user_type` | `NumbersV2EndUserType` / `AsyncNumbersV2EndUserType` | 2 | [map/operations/numbers_v2_end_user_type.md](map/operations/numbers_v2_end_user_type.md) |
| `client.numbers_v2_evaluation` | `NumbersV2Evaluation` / `AsyncNumbersV2Evaluation` | 3 | [map/operations/numbers_v2_evaluation.md](map/operations/numbers_v2_evaluation.md) |
| `client.numbers_v2_hosted_number_order_api` | `NumbersV2HostedNumberOrderApi` / `AsyncNumbersV2HostedNumberOrderApi` | 5 | [map/operations/numbers_v2_hosted_number_order_api.md](map/operations/numbers_v2_hosted_number_order_api.md) |
| `client.numbers_v2_item_assignment` | `NumbersV2ItemAssignment` / `AsyncNumbersV2ItemAssignment` | 4 | [map/operations/numbers_v2_item_assignment.md](map/operations/numbers_v2_item_assignment.md) |
| `client.numbers_v2_regulation` | `NumbersV2Regulation` / `AsyncNumbersV2Regulation` | 2 | [map/operations/numbers_v2_regulation.md](map/operations/numbers_v2_regulation.md) |
| `client.numbers_v2_replace_items` | `NumbersV2ReplaceItems` / `AsyncNumbersV2ReplaceItems` | 1 | [map/operations/numbers_v2_replace_items.md](map/operations/numbers_v2_replace_items.md) |
| `client.numbers_v2_supporting_document` | `NumbersV2SupportingDocument` / `AsyncNumbersV2SupportingDocument` | 5 | [map/operations/numbers_v2_supporting_document.md](map/operations/numbers_v2_supporting_document.md) |
| `client.numbers_v2_supporting_document_type` | `NumbersV2SupportingDocumentType` / `AsyncNumbersV2SupportingDocumentType` | 2 | [map/operations/numbers_v2_supporting_document_type.md](map/operations/numbers_v2_supporting_document_type.md) |
| `client.numbers_v3_hosted_numbers_hosted_number_order_api` | `NumbersV3HostedNumbersHostedNumberOrderApi` / `AsyncNumbersV3HostedNumbersHostedNumberOrderApi` | 1 | [map/operations/numbers_v3_hosted_numbers_hosted_number_order_api.md](map/operations/numbers_v3_hosted_numbers_hosted_number_order_api.md) |
| `client.proxy_v1_interaction` | `ProxyV1Interaction` / `AsyncProxyV1Interaction` | 3 | [map/operations/proxy_v1_interaction.md](map/operations/proxy_v1_interaction.md) |
| `client.proxy_v1_message_interaction` | `ProxyV1MessageInteraction` / `AsyncProxyV1MessageInteraction` | 3 | [map/operations/proxy_v1_message_interaction.md](map/operations/proxy_v1_message_interaction.md) |
| `client.proxy_v1_participant` | `ProxyV1Participant` / `AsyncProxyV1Participant` | 4 | [map/operations/proxy_v1_participant.md](map/operations/proxy_v1_participant.md) |
| `client.proxy_v1_phone_number` | `ProxyV1PhoneNumber` / `AsyncProxyV1PhoneNumber` | 5 | [map/operations/proxy_v1_phone_number.md](map/operations/proxy_v1_phone_number.md) |
| `client.proxy_v1_service_api` | `ProxyV1ServiceApi` / `AsyncProxyV1ServiceApi` | 5 | [map/operations/proxy_v1_service_api.md](map/operations/proxy_v1_service_api.md) |
| `client.proxy_v1_session` | `ProxyV1Session` / `AsyncProxyV1Session` | 5 | [map/operations/proxy_v1_session.md](map/operations/proxy_v1_session.md) |
| `client.studio_v1_engagement` | `StudioV1Engagement` / `AsyncStudioV1Engagement` | 4 | [map/operations/studio_v1_engagement.md](map/operations/studio_v1_engagement.md) |
| `client.studio_v1_engagement_context` | `StudioV1EngagementContext` / `AsyncStudioV1EngagementContext` | 1 | [map/operations/studio_v1_engagement_context.md](map/operations/studio_v1_engagement_context.md) |
| `client.studio_v1_execution` | `StudioV1Execution` / `AsyncStudioV1Execution` | 5 | [map/operations/studio_v1_execution.md](map/operations/studio_v1_execution.md) |
| `client.studio_v1_execution_context` | `StudioV1ExecutionContext` / `AsyncStudioV1ExecutionContext` | 1 | [map/operations/studio_v1_execution_context.md](map/operations/studio_v1_execution_context.md) |
| `client.studio_v1_execution_step` | `StudioV1ExecutionStep` / `AsyncStudioV1ExecutionStep` | 2 | [map/operations/studio_v1_execution_step.md](map/operations/studio_v1_execution_step.md) |
| `client.studio_v1_execution_step_context` | `StudioV1ExecutionStepContext` / `AsyncStudioV1ExecutionStepContext` | 1 | [map/operations/studio_v1_execution_step_context.md](map/operations/studio_v1_execution_step_context.md) |
| `client.studio_v1_flow_api` | `StudioV1FlowApi` / `AsyncStudioV1FlowApi` | 3 | [map/operations/studio_v1_flow_api.md](map/operations/studio_v1_flow_api.md) |
| `client.studio_v1_step` | `StudioV1Step` / `AsyncStudioV1Step` | 2 | [map/operations/studio_v1_step.md](map/operations/studio_v1_step.md) |
| `client.studio_v1_step_context` | `StudioV1StepContext` / `AsyncStudioV1StepContext` | 1 | [map/operations/studio_v1_step_context.md](map/operations/studio_v1_step_context.md) |
| `client.studio_v2_execution` | `StudioV2Execution` / `AsyncStudioV2Execution` | 5 | [map/operations/studio_v2_execution.md](map/operations/studio_v2_execution.md) |
| `client.studio_v2_execution_context` | `StudioV2ExecutionContext` / `AsyncStudioV2ExecutionContext` | 1 | [map/operations/studio_v2_execution_context.md](map/operations/studio_v2_execution_context.md) |
| `client.studio_v2_execution_step` | `StudioV2ExecutionStep` / `AsyncStudioV2ExecutionStep` | 2 | [map/operations/studio_v2_execution_step.md](map/operations/studio_v2_execution_step.md) |
| `client.studio_v2_execution_step_context` | `StudioV2ExecutionStepContext` / `AsyncStudioV2ExecutionStepContext` | 1 | [map/operations/studio_v2_execution_step_context.md](map/operations/studio_v2_execution_step_context.md) |
| `client.studio_v2_flow_api` | `StudioV2FlowApi` / `AsyncStudioV2FlowApi` | 5 | [map/operations/studio_v2_flow_api.md](map/operations/studio_v2_flow_api.md) |
| `client.studio_v2_flow_revision` | `StudioV2FlowRevision` / `AsyncStudioV2FlowRevision` | 2 | [map/operations/studio_v2_flow_revision.md](map/operations/studio_v2_flow_revision.md) |
| `client.studio_v2_flow_test_user_api` | `StudioV2FlowTestUserApi` / `AsyncStudioV2FlowTestUserApi` | 2 | [map/operations/studio_v2_flow_test_user_api.md](map/operations/studio_v2_flow_test_user_api.md) |
| `client.studio_v2_flow_validate_api` | `StudioV2FlowValidateApi` / `AsyncStudioV2FlowValidateApi` | 1 | [map/operations/studio_v2_flow_validate_api.md](map/operations/studio_v2_flow_validate_api.md) |
| `client.sync_v1_document` | `SyncV1Document` / `AsyncSyncV1Document` | 5 | [map/operations/sync_v1_document.md](map/operations/sync_v1_document.md) |
| `client.sync_v1_document_permission` | `SyncV1DocumentPermission` / `AsyncSyncV1DocumentPermission` | 4 | [map/operations/sync_v1_document_permission.md](map/operations/sync_v1_document_permission.md) |
| `client.sync_v1_service_api` | `SyncV1ServiceApi` / `AsyncSyncV1ServiceApi` | 5 | [map/operations/sync_v1_service_api.md](map/operations/sync_v1_service_api.md) |
| `client.sync_v1_stream_message` | `SyncV1StreamMessage` / `AsyncSyncV1StreamMessage` | 1 | [map/operations/sync_v1_stream_message.md](map/operations/sync_v1_stream_message.md) |
| `client.sync_v1_sync_list` | `SyncV1SyncList` / `AsyncSyncV1SyncList` | 5 | [map/operations/sync_v1_sync_list.md](map/operations/sync_v1_sync_list.md) |
| `client.sync_v1_sync_list_item` | `SyncV1SyncListItem` / `AsyncSyncV1SyncListItem` | 5 | [map/operations/sync_v1_sync_list_item.md](map/operations/sync_v1_sync_list_item.md) |
| `client.sync_v1_sync_list_permission` | `SyncV1SyncListPermission` / `AsyncSyncV1SyncListPermission` | 4 | [map/operations/sync_v1_sync_list_permission.md](map/operations/sync_v1_sync_list_permission.md) |
| `client.sync_v1_sync_map` | `SyncV1SyncMap` / `AsyncSyncV1SyncMap` | 5 | [map/operations/sync_v1_sync_map.md](map/operations/sync_v1_sync_map.md) |
| `client.sync_v1_sync_map_item` | `SyncV1SyncMapItem` / `AsyncSyncV1SyncMapItem` | 5 | [map/operations/sync_v1_sync_map_item.md](map/operations/sync_v1_sync_map_item.md) |
| `client.sync_v1_sync_map_permission` | `SyncV1SyncMapPermission` / `AsyncSyncV1SyncMapPermission` | 4 | [map/operations/sync_v1_sync_map_permission.md](map/operations/sync_v1_sync_map_permission.md) |
| `client.sync_v1_sync_stream` | `SyncV1SyncStream` / `AsyncSyncV1SyncStream` | 5 | [map/operations/sync_v1_sync_stream.md](map/operations/sync_v1_sync_stream.md) |
| `client.taskrouter_v1_activity` | `TaskrouterV1Activity` / `AsyncTaskrouterV1Activity` | 5 | [map/operations/taskrouter_v1_activity.md](map/operations/taskrouter_v1_activity.md) |
| `client.taskrouter_v1_event` | `TaskrouterV1Event` / `AsyncTaskrouterV1Event` | 2 | [map/operations/taskrouter_v1_event.md](map/operations/taskrouter_v1_event.md) |
| `client.taskrouter_v1_task` | `TaskrouterV1Task` / `AsyncTaskrouterV1Task` | 5 | [map/operations/taskrouter_v1_task.md](map/operations/taskrouter_v1_task.md) |
| `client.taskrouter_v1_task_channel` | `TaskrouterV1TaskChannel` / `AsyncTaskrouterV1TaskChannel` | 5 | [map/operations/taskrouter_v1_task_channel.md](map/operations/taskrouter_v1_task_channel.md) |
| `client.taskrouter_v1_task_queue` | `TaskrouterV1TaskQueue` / `AsyncTaskrouterV1TaskQueue` | 5 | [map/operations/taskrouter_v1_task_queue.md](map/operations/taskrouter_v1_task_queue.md) |
| `client.taskrouter_v1_task_queue_bulk_real_time_statistics` | `TaskrouterV1TaskQueueBulkRealTimeStatistics` / `AsyncTaskrouterV1TaskQueueBulkRealTimeStatistics` | 1 | [map/operations/taskrouter_v1_task_queue_bulk_real_time_statistics.md](map/operations/taskrouter_v1_task_queue_bulk_real_time_statistics.md) |
| `client.taskrouter_v1_task_queue_cumulative_statistics` | `TaskrouterV1TaskQueueCumulativeStatistics` / `AsyncTaskrouterV1TaskQueueCumulativeStatistics` | 1 | [map/operations/taskrouter_v1_task_queue_cumulative_statistics.md](map/operations/taskrouter_v1_task_queue_cumulative_statistics.md) |
| `client.taskrouter_v1_task_queue_real_time_statistics` | `TaskrouterV1TaskQueueRealTimeStatistics` / `AsyncTaskrouterV1TaskQueueRealTimeStatistics` | 1 | [map/operations/taskrouter_v1_task_queue_real_time_statistics.md](map/operations/taskrouter_v1_task_queue_real_time_statistics.md) |
| `client.taskrouter_v1_task_queue_statistics` | `TaskrouterV1TaskQueueStatistics` / `AsyncTaskrouterV1TaskQueueStatistics` | 1 | [map/operations/taskrouter_v1_task_queue_statistics.md](map/operations/taskrouter_v1_task_queue_statistics.md) |
| `client.taskrouter_v1_task_queues_statistics` | `TaskrouterV1TaskQueuesStatistics` / `AsyncTaskrouterV1TaskQueuesStatistics` | 1 | [map/operations/taskrouter_v1_task_queues_statistics.md](map/operations/taskrouter_v1_task_queues_statistics.md) |
| `client.taskrouter_v1_task_reservation` | `TaskrouterV1TaskReservation` / `AsyncTaskrouterV1TaskReservation` | 3 | [map/operations/taskrouter_v1_task_reservation.md](map/operations/taskrouter_v1_task_reservation.md) |
| `client.taskrouter_v1_worker` | `TaskrouterV1Worker` / `AsyncTaskrouterV1Worker` | 5 | [map/operations/taskrouter_v1_worker.md](map/operations/taskrouter_v1_worker.md) |
| `client.taskrouter_v1_worker_channel` | `TaskrouterV1WorkerChannel` / `AsyncTaskrouterV1WorkerChannel` | 3 | [map/operations/taskrouter_v1_worker_channel.md](map/operations/taskrouter_v1_worker_channel.md) |
| `client.taskrouter_v1_worker_reservation` | `TaskrouterV1WorkerReservation` / `AsyncTaskrouterV1WorkerReservation` | 3 | [map/operations/taskrouter_v1_worker_reservation.md](map/operations/taskrouter_v1_worker_reservation.md) |
| `client.taskrouter_v1_worker_statistics` | `TaskrouterV1WorkerStatistics` / `AsyncTaskrouterV1WorkerStatistics` | 1 | [map/operations/taskrouter_v1_worker_statistics.md](map/operations/taskrouter_v1_worker_statistics.md) |
| `client.taskrouter_v1_workers_cumulative_statistics` | `TaskrouterV1WorkersCumulativeStatistics` / `AsyncTaskrouterV1WorkersCumulativeStatistics` | 1 | [map/operations/taskrouter_v1_workers_cumulative_statistics.md](map/operations/taskrouter_v1_workers_cumulative_statistics.md) |
| `client.taskrouter_v1_workers_real_time_statistics` | `TaskrouterV1WorkersRealTimeStatistics` / `AsyncTaskrouterV1WorkersRealTimeStatistics` | 1 | [map/operations/taskrouter_v1_workers_real_time_statistics.md](map/operations/taskrouter_v1_workers_real_time_statistics.md) |
| `client.taskrouter_v1_workers_statistics` | `TaskrouterV1WorkersStatistics` / `AsyncTaskrouterV1WorkersStatistics` | 1 | [map/operations/taskrouter_v1_workers_statistics.md](map/operations/taskrouter_v1_workers_statistics.md) |
| `client.taskrouter_v1_workflow` | `TaskrouterV1Workflow` / `AsyncTaskrouterV1Workflow` | 5 | [map/operations/taskrouter_v1_workflow.md](map/operations/taskrouter_v1_workflow.md) |
| `client.taskrouter_v1_workflow_cumulative_statistics` | `TaskrouterV1WorkflowCumulativeStatistics` / `AsyncTaskrouterV1WorkflowCumulativeStatistics` | 1 | [map/operations/taskrouter_v1_workflow_cumulative_statistics.md](map/operations/taskrouter_v1_workflow_cumulative_statistics.md) |
| `client.taskrouter_v1_workflow_real_time_statistics` | `TaskrouterV1WorkflowRealTimeStatistics` / `AsyncTaskrouterV1WorkflowRealTimeStatistics` | 1 | [map/operations/taskrouter_v1_workflow_real_time_statistics.md](map/operations/taskrouter_v1_workflow_real_time_statistics.md) |
| `client.taskrouter_v1_workflow_statistics` | `TaskrouterV1WorkflowStatistics` / `AsyncTaskrouterV1WorkflowStatistics` | 1 | [map/operations/taskrouter_v1_workflow_statistics.md](map/operations/taskrouter_v1_workflow_statistics.md) |
| `client.taskrouter_v1_workspace_api` | `TaskrouterV1WorkspaceApi` / `AsyncTaskrouterV1WorkspaceApi` | 5 | [map/operations/taskrouter_v1_workspace_api.md](map/operations/taskrouter_v1_workspace_api.md) |
| `client.taskrouter_v1_workspace_cumulative_statistics` | `TaskrouterV1WorkspaceCumulativeStatistics` / `AsyncTaskrouterV1WorkspaceCumulativeStatistics` | 1 | [map/operations/taskrouter_v1_workspace_cumulative_statistics.md](map/operations/taskrouter_v1_workspace_cumulative_statistics.md) |
| `client.taskrouter_v1_workspace_real_time_statistics` | `TaskrouterV1WorkspaceRealTimeStatistics` / `AsyncTaskrouterV1WorkspaceRealTimeStatistics` | 1 | [map/operations/taskrouter_v1_workspace_real_time_statistics.md](map/operations/taskrouter_v1_workspace_real_time_statistics.md) |
| `client.taskrouter_v1_workspace_statistics` | `TaskrouterV1WorkspaceStatistics` / `AsyncTaskrouterV1WorkspaceStatistics` | 1 | [map/operations/taskrouter_v1_workspace_statistics.md](map/operations/taskrouter_v1_workspace_statistics.md) |
| `client.trusthub_v1_compliance_inquiries` | `TrusthubV1ComplianceInquiries` / `AsyncTrusthubV1ComplianceInquiries` | 2 | [map/operations/trusthub_v1_compliance_inquiries.md](map/operations/trusthub_v1_compliance_inquiries.md) |
| `client.trusthub_v1_compliance_registration_inquiries` | `TrusthubV1ComplianceRegistrationInquiries` / `AsyncTrusthubV1ComplianceRegistrationInquiries` | 2 | [map/operations/trusthub_v1_compliance_registration_inquiries.md](map/operations/trusthub_v1_compliance_registration_inquiries.md) |
| `client.trusthub_v1_compliance_tollfree_inquiries` | `TrusthubV1ComplianceTollfreeInquiries` / `AsyncTrusthubV1ComplianceTollfreeInquiries` | 1 | [map/operations/trusthub_v1_compliance_tollfree_inquiries.md](map/operations/trusthub_v1_compliance_tollfree_inquiries.md) |
| `client.trusthub_v1_customer_profiles` | `TrusthubV1CustomerProfiles` / `AsyncTrusthubV1CustomerProfiles` | 5 | [map/operations/trusthub_v1_customer_profiles.md](map/operations/trusthub_v1_customer_profiles.md) |
| `client.trusthub_v1_customer_profiles_channel_endpoint_assignment` | `TrusthubV1CustomerProfilesChannelEndpointAssignment` / `AsyncTrusthubV1CustomerProfilesChannelEndpointAssignment` | 4 | [map/operations/trusthub_v1_customer_profiles_channel_endpoint_assignment.md](map/operations/trusthub_v1_customer_profiles_channel_endpoint_assignment.md) |
| `client.trusthub_v1_customer_profiles_entity_assignments` | `TrusthubV1CustomerProfilesEntityAssignments` / `AsyncTrusthubV1CustomerProfilesEntityAssignments` | 4 | [map/operations/trusthub_v1_customer_profiles_entity_assignments.md](map/operations/trusthub_v1_customer_profiles_entity_assignments.md) |
| `client.trusthub_v1_customer_profiles_evaluations` | `TrusthubV1CustomerProfilesEvaluations` / `AsyncTrusthubV1CustomerProfilesEvaluations` | 3 | [map/operations/trusthub_v1_customer_profiles_evaluations.md](map/operations/trusthub_v1_customer_profiles_evaluations.md) |
| `client.trusthub_v1_end_user_api` | `TrusthubV1EndUserApi` / `AsyncTrusthubV1EndUserApi` | 5 | [map/operations/trusthub_v1_end_user_api.md](map/operations/trusthub_v1_end_user_api.md) |
| `client.trusthub_v1_end_user_type_api` | `TrusthubV1EndUserTypeApi` / `AsyncTrusthubV1EndUserTypeApi` | 2 | [map/operations/trusthub_v1_end_user_type_api.md](map/operations/trusthub_v1_end_user_type_api.md) |
| `client.trusthub_v1_policies_api` | `TrusthubV1PoliciesApi` / `AsyncTrusthubV1PoliciesApi` | 2 | [map/operations/trusthub_v1_policies_api.md](map/operations/trusthub_v1_policies_api.md) |
| `client.trusthub_v1_supporting_document_api` | `TrusthubV1SupportingDocumentApi` / `AsyncTrusthubV1SupportingDocumentApi` | 5 | [map/operations/trusthub_v1_supporting_document_api.md](map/operations/trusthub_v1_supporting_document_api.md) |
| `client.trusthub_v1_supporting_document_type_api` | `TrusthubV1SupportingDocumentTypeApi` / `AsyncTrusthubV1SupportingDocumentTypeApi` | 2 | [map/operations/trusthub_v1_supporting_document_type_api.md](map/operations/trusthub_v1_supporting_document_type_api.md) |
| `client.trusthub_v1_trust_products` | `TrusthubV1TrustProducts` / `AsyncTrusthubV1TrustProducts` | 5 | [map/operations/trusthub_v1_trust_products.md](map/operations/trusthub_v1_trust_products.md) |
| `client.trusthub_v1_trust_products_channel_endpoint_assignment` | `TrusthubV1TrustProductsChannelEndpointAssignment` / `AsyncTrusthubV1TrustProductsChannelEndpointAssignment` | 4 | [map/operations/trusthub_v1_trust_products_channel_endpoint_assignment.md](map/operations/trusthub_v1_trust_products_channel_endpoint_assignment.md) |
| `client.trusthub_v1_trust_products_entity_assignments` | `TrusthubV1TrustProductsEntityAssignments` / `AsyncTrusthubV1TrustProductsEntityAssignments` | 4 | [map/operations/trusthub_v1_trust_products_entity_assignments.md](map/operations/trusthub_v1_trust_products_entity_assignments.md) |
| `client.trusthub_v1_trust_products_evaluations` | `TrusthubV1TrustProductsEvaluations` / `AsyncTrusthubV1TrustProductsEvaluations` | 3 | [map/operations/trusthub_v1_trust_products_evaluations.md](map/operations/trusthub_v1_trust_products_evaluations.md) |
| `client.twilio_insights` | `TwilioInsights` / `AsyncTwilioInsights` | 3 | [map/operations/twilio_insights.md](map/operations/twilio_insights.md) |
| `client.v2_short_code_applications` | `V2ShortCodeApplications` / `AsyncV2ShortCodeApplications` | 3 | [map/operations/v2_short_code_applications.md](map/operations/v2_short_code_applications.md) |
| `client.verify_v2_access_token` | `VerifyV2AccessToken` / `AsyncVerifyV2AccessToken` | 2 | [map/operations/verify_v2_access_token.md](map/operations/verify_v2_access_token.md) |
| `client.verify_v2_bucket` | `VerifyV2Bucket` / `AsyncVerifyV2Bucket` | 5 | [map/operations/verify_v2_bucket.md](map/operations/verify_v2_bucket.md) |
| `client.verify_v2_challenge` | `VerifyV2Challenge` / `AsyncVerifyV2Challenge` | 4 | [map/operations/verify_v2_challenge.md](map/operations/verify_v2_challenge.md) |
| `client.verify_v2_entity` | `VerifyV2Entity` / `AsyncVerifyV2Entity` | 4 | [map/operations/verify_v2_entity.md](map/operations/verify_v2_entity.md) |
| `client.verify_v2_factor` | `VerifyV2Factor` / `AsyncVerifyV2Factor` | 4 | [map/operations/verify_v2_factor.md](map/operations/verify_v2_factor.md) |
| `client.verify_v2_form_api` | `VerifyV2FormApi` / `AsyncVerifyV2FormApi` | 1 | [map/operations/verify_v2_form_api.md](map/operations/verify_v2_form_api.md) |
| `client.verify_v2_messaging_configuration` | `VerifyV2MessagingConfiguration` / `AsyncVerifyV2MessagingConfiguration` | 5 | [map/operations/verify_v2_messaging_configuration.md](map/operations/verify_v2_messaging_configuration.md) |
| `client.verify_v2_new_challenge` | `VerifyV2NewChallenge` / `AsyncVerifyV2NewChallenge` | 1 | [map/operations/verify_v2_new_challenge.md](map/operations/verify_v2_new_challenge.md) |
| `client.verify_v2_new_factor` | `VerifyV2NewFactor` / `AsyncVerifyV2NewFactor` | 2 | [map/operations/verify_v2_new_factor.md](map/operations/verify_v2_new_factor.md) |
| `client.verify_v2_notification` | `VerifyV2Notification` / `AsyncVerifyV2Notification` | 1 | [map/operations/verify_v2_notification.md](map/operations/verify_v2_notification.md) |
| `client.verify_v2_rate_limit` | `VerifyV2RateLimit` / `AsyncVerifyV2RateLimit` | 5 | [map/operations/verify_v2_rate_limit.md](map/operations/verify_v2_rate_limit.md) |
| `client.verify_v2_safelist_api` | `VerifyV2SafelistApi` / `AsyncVerifyV2SafelistApi` | 3 | [map/operations/verify_v2_safelist_api.md](map/operations/verify_v2_safelist_api.md) |
| `client.verify_v2_service_api` | `VerifyV2ServiceApi` / `AsyncVerifyV2ServiceApi` | 5 | [map/operations/verify_v2_service_api.md](map/operations/verify_v2_service_api.md) |
| `client.verify_v2_template` | `VerifyV2Template` / `AsyncVerifyV2Template` | 1 | [map/operations/verify_v2_template.md](map/operations/verify_v2_template.md) |
| `client.verify_v2_verification` | `VerifyV2Verification` / `AsyncVerifyV2Verification` | 3 | [map/operations/verify_v2_verification.md](map/operations/verify_v2_verification.md) |
| `client.verify_v2_verification_attempt_api` | `VerifyV2VerificationAttemptApi` / `AsyncVerifyV2VerificationAttemptApi` | 2 | [map/operations/verify_v2_verification_attempt_api.md](map/operations/verify_v2_verification_attempt_api.md) |
| `client.verify_v2_verification_attempts_summary_api` | `VerifyV2VerificationAttemptsSummaryApi` / `AsyncVerifyV2VerificationAttemptsSummaryApi` | 1 | [map/operations/verify_v2_verification_attempts_summary_api.md](map/operations/verify_v2_verification_attempts_summary_api.md) |
| `client.verify_v2_verification_check` | `VerifyV2VerificationCheck` / `AsyncVerifyV2VerificationCheck` | 1 | [map/operations/verify_v2_verification_check.md](map/operations/verify_v2_verification_check.md) |
| `client.verify_v2_webhook` | `VerifyV2Webhook` / `AsyncVerifyV2Webhook` | 5 | [map/operations/verify_v2_webhook.md](map/operations/verify_v2_webhook.md) |
| `client.video_v1_anonymize` | `VideoV1Anonymize` / `AsyncVideoV1Anonymize` | 1 | [map/operations/video_v1_anonymize.md](map/operations/video_v1_anonymize.md) |
| `client.video_v1_composition_api` | `VideoV1CompositionApi` / `AsyncVideoV1CompositionApi` | 4 | [map/operations/video_v1_composition_api.md](map/operations/video_v1_composition_api.md) |
| `client.video_v1_composition_hook_api` | `VideoV1CompositionHookApi` / `AsyncVideoV1CompositionHookApi` | 5 | [map/operations/video_v1_composition_hook_api.md](map/operations/video_v1_composition_hook_api.md) |
| `client.video_v1_composition_settings_api` | `VideoV1CompositionSettingsApi` / `AsyncVideoV1CompositionSettingsApi` | 2 | [map/operations/video_v1_composition_settings_api.md](map/operations/video_v1_composition_settings_api.md) |
| `client.video_v1_participant` | `VideoV1Participant` / `AsyncVideoV1Participant` | 3 | [map/operations/video_v1_participant.md](map/operations/video_v1_participant.md) |
| `client.video_v1_published_track` | `VideoV1PublishedTrack` / `AsyncVideoV1PublishedTrack` | 2 | [map/operations/video_v1_published_track.md](map/operations/video_v1_published_track.md) |
| `client.video_v1_recording_api` | `VideoV1RecordingApi` / `AsyncVideoV1RecordingApi` | 3 | [map/operations/video_v1_recording_api.md](map/operations/video_v1_recording_api.md) |
| `client.video_v1_recording_rules` | `VideoV1RecordingRules` / `AsyncVideoV1RecordingRules` | 2 | [map/operations/video_v1_recording_rules.md](map/operations/video_v1_recording_rules.md) |
| `client.video_v1_recording_settings_api` | `VideoV1RecordingSettingsApi` / `AsyncVideoV1RecordingSettingsApi` | 2 | [map/operations/video_v1_recording_settings_api.md](map/operations/video_v1_recording_settings_api.md) |
| `client.video_v1_room_api` | `VideoV1RoomApi` / `AsyncVideoV1RoomApi` | 4 | [map/operations/video_v1_room_api.md](map/operations/video_v1_room_api.md) |
| `client.video_v1_room_recording` | `VideoV1RoomRecording` / `AsyncVideoV1RoomRecording` | 3 | [map/operations/video_v1_room_recording.md](map/operations/video_v1_room_recording.md) |
| `client.video_v1_subscribe_rules` | `VideoV1SubscribeRules` / `AsyncVideoV1SubscribeRules` | 2 | [map/operations/video_v1_subscribe_rules.md](map/operations/video_v1_subscribe_rules.md) |
| `client.video_v1_subscribed_track` | `VideoV1SubscribedTrack` / `AsyncVideoV1SubscribedTrack` | 2 | [map/operations/video_v1_subscribed_track.md](map/operations/video_v1_subscribed_track.md) |
| `client.video_v1_transcriptions` | `VideoV1Transcriptions` / `AsyncVideoV1Transcriptions` | 4 | [map/operations/video_v1_transcriptions.md](map/operations/video_v1_transcriptions.md) |

---

## Models — where they live, how to build them

**Shapes live only in the source.** Every module under `twilio_sdk/models/` declares one type plus its input companion, and every module under `twilio_sdk/errors/` one alias plus the mapper that builds it; no two share a name. Take a type's module from the operation's **Type sources** table. When no retrieved chunk names it, the module is the type name in snake_case under the kind's directory below (`AccountsCallsRecordingsSidJson201041408Error` ↔ `accounts_calls_recordings_sid_json201041408_error.py`; an error alias drops its `Body` suffix: `CreateCommunicationInConversationErrorBody` ↔ `create_communication_in_conversation_error.py`). Never grep for a type.

| Group | Count | Directory (module = `<type_name>.py`) |
| --- | --- | --- |
| Models (`SdkBaseModel` pydantic classes) | 896 | `twilio_sdk/models/` |
| Enums (`Enum` over `str`) — Python member names + wire values | 455 | `twilio_sdk/models/enums/` |
| Unions (discriminated) — `TypeAlias` over the arms, tagged via `WireDiscriminator(…)` | 1 | `twilio_sdk/models/unions/` |
| Unions (plain) — `TypeAlias` over the arms | 3 | `twilio_sdk/models/unions/` |
| Error aliases (one per Case A operation) | 37 | `twilio_sdk/errors/` |

Conventions: a model is a `SdkBaseModel` (pydantic) class; a field whose wire name differs from its Python name carries it as `Field(alias=…)` (`channel_id` ↔ `"channelId"`) — read the alias off the field rather than deriving it. An omittable field is annotated `Optional[T]` and defaults to `UNSET`, and one that may also be explicitly null is `OptionalNullable[T]`; both come from `core` and neither is `typing.Optional` — there is no `None` arm unless the spec declared the property nullable, so passing `None` to the first is a type error rather than a value that serializes.

Every model, enum and union also has an **input companion**, exported beside it from the same package (`AccountsCallsRecordingsSidJson201041408Error` ↔ `AccountsCallsRecordingsSidJson201041408ErrorDict`). Wherever a signature names the companion you may pass either the model instance or a plain dict with the same keys, whichever reads better at the call site. An enum is a real `Enum` subclass over `str`; its companion is spelled `<Name>OrStr` or `<Name>OrInt` (`AccountType` ↔ `AccountTypeOrStr`) and additionally accepts a wire value this SDK version does not know. A union is a `TypeAlias` over its arms, ending in `Unknown`: a value this SDK version does not know, kept as it arrived in `.root` and sent back unchanged. A discriminated one names the wire key its arms are told apart by, so build the arm you mean and the union supplies the tag for any arm whose own schema does not declare it; only a tag it does not list becomes `Unknown`. An untagged one takes the first arm, in the order listed, that accepts the value.

Import paths by content type (`from <package> import <Name>`):

| Contents | Import from |
| --- | --- |
| Client (root) | `twilio_sdk` |
| Operation controllers | `twilio_sdk.apis` |
| Models | `twilio_sdk.models` |
| Enums | `twilio_sdk.models.enums` |
| Unions | `twilio_sdk.models.unions`, `twilio_sdk.models` |
| Error aliases | `twilio_sdk.errors` |
| Core runtime (`SdkError`, `ApiError`, `ApiResult`, `RawError`, …) | `twilio_sdk.core` |

---

## Servers & auth

**Basic auth.** Pass `account_sid_auth_token={"username": …, "password": …}`, a `BasicAuthCredentials`, or a function returning one. A function is called on every request (an `async def` on the async client) and must return the credential: one that returns `None` raises `AuthSchemeError` before anything is sent. Left unset in code, it is read from `TWILIO_SDK_ACCOUNT_SID_AUTH_TOKEN_USERNAME` and `TWILIO_SDK_ACCOUNT_SID_AUTH_TOKEN_PASSWORD`.

Operation blocks name their scheme in an **Auth** bullet; an operation whose spec declares no scheme carries no such bullet.

- `AND` — every scheme listed must be configured for the call to succeed.
- `OR` — any one of the schemes listed can be used; the first one you configured is the one sent, in the order listed.

A credential an operation requires but you did not configure fails that call with `AuthSchemeError` before anything is sent, naming the missing keyword; it is never sent anonymously. A keyword left unset in code is read from its environment variables once, when the client is built; a blank variable counts as unset, and a credentials object is read only when every member it requires is set. A `401` to a token the SDK issued drops that token and re-sends the call once with a fresh one; a `401` to a Basic, bearer or API-key credential is returned as it is.

**One environment.** The spec declares a single environment, so no `environment` keyword exists and there is nothing to select.

**15 servers.** Base-URL templates and override points (`twilio_sdk/server/server_config.py`):

| Server | Base URL | Override point |
| --- | --- | --- |
| `default` | `https://api.twilio.com` | `{"default": {"base_url": …}}` |
| `default_twilio_messaging` | `https://messaging.twilio.com` | `{"default_twilio_messaging": {"base_url": …}}` |
| `default_twilio_content` | `https://content.twilio.com` | `{"default_twilio_content": {"base_url": …}}` |
| `default_twilio_verify` | `https://verify.twilio.com` | `{"default_twilio_verify": {"base_url": …}}` |
| `default_twilio_lookups` | `https://lookups.twilio.com` | `{"default_twilio_lookups": {"base_url": …}}` |
| `default_twilio_numbers` | `https://numbers.twilio.com` | `{"default_twilio_numbers": {"base_url": …}}` |
| `default_twilio_video` | `https://video.twilio.com` | `{"default_twilio_video": {"base_url": …}}` |
| `default_twilio_conversations` | `https://conversations.twilio.com` | `{"default_twilio_conversations": {"base_url": …}}` |
| `default_twilio_taskrouter` | `https://taskrouter.twilio.com` | `{"default_twilio_taskrouter": {"base_url": …}}` |
| `default_twilio_trusthub` | `https://trusthub.twilio.com` | `{"default_twilio_trusthub": {"base_url": …}}` |
| `default_twilio_proxy` | `https://proxy.twilio.com` | `{"default_twilio_proxy": {"base_url": …}}` |
| `default_twilio_studio` | `https://studio.twilio.com` | `{"default_twilio_studio": {"base_url": …}}` |
| `default_twilio_sync` | `https://sync.twilio.com` | `{"default_twilio_sync": {"base_url": …}}` |
| `default_twilio_flex` | `https://flex-api.twilio.com` | `{"default_twilio_flex": {"base_url": …}}` |
| `default_twilio_insights` | `https://insights.twilio.com` | `{"default_twilio_insights": {"base_url": …}}` |

Override any of these by passing `server_config=` a dict nested exactly as the columns above read — `{"default": {"base_url": …}}` — with each row's variables sitting beside its `base_url`.

