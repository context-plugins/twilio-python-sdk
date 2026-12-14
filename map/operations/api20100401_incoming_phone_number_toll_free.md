<!-- Generated file — do not edit; regenerated with the SDK. -->

# Api20100401IncomingPhoneNumberTollFree — operations

Accessor: `client.api20100401_incoming_phone_number_toll_free` · Source: `twilio_sdk/apis/api20100401_incoming_phone_number_toll_free.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.api20100401_incoming_phone_number_toll_free.create_incoming_phone_number_toll_free

- **Route**: `POST /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers/TollFree.json`
- **Auth**: `account_sid_auth_token`
- **Server**: `default`
- **Signature**: `def create_incoming_phone_number_toll_free(account_sid: str, phone_number: str, *, api_version: str | None = None, friendly_name: str | None = None, sms_application_sid: str | None = None, sms_fallback_method: SmsFallbackMethodVariantUfzvvcOrStr | None = None, sms_fallback_url: str | None = None, sms_method: SmsMethodVariantEemfnwOrStr | None = None, sms_url: str | None = None, status_callback: str | None = None, status_callback_method: StatusCallbackMethodVariantSsrqoeOrStr | None = None, voice_application_sid: str | None = None, voice_caller_id_lookup: bool | None = None, voice_fallback_method: VoiceFallbackMethodVariantVdnibmOrStr | None = None, voice_fallback_url: str | None = None, voice_method: VoiceMethodVariantUymmjmOrStr | None = None, voice_url: str | None = None, identity_sid: str | None = None, address_sid: str | None = None, emergency_status: IncomingPhoneNumberTollFreeEnumEmergencyStatusOrStr | None = None, emergency_address_sid: str | None = None, trunk_sid: str | None = None, voice_receive_mode: IncomingPhoneNumberTollFreeEnumVoiceReceiveModeOrStr | None = None, bundle_sid: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_sid`, `phone_number`
- **Params**: `account_sid` — path `AccountSid` · `phone_number` — form field `PhoneNumber` · `api_version` — form field `ApiVersion` · `friendly_name` — form field `FriendlyName` · `sms_application_sid` — form field `SmsApplicationSid` · `sms_fallback_method` — form field `SmsFallbackMethod` · `sms_fallback_url` — form field `SmsFallbackUrl` · `sms_method` — form field `SmsMethod` · `sms_url` — form field `SmsUrl` · `status_callback` — form field `StatusCallback` · `status_callback_method` — form field `StatusCallbackMethod` · `voice_application_sid` — form field `VoiceApplicationSid` · `voice_caller_id_lookup` — form field `VoiceCallerIdLookup` · `voice_fallback_method` — form field `VoiceFallbackMethod` · `voice_fallback_url` — form field `VoiceFallbackUrl` · `voice_method` — form field `VoiceMethod` · `voice_url` — form field `VoiceUrl` · `identity_sid` — form field `IdentitySid` · `address_sid` — form field `AddressSid` · `emergency_status` — form field `EmergencyStatus` · `emergency_address_sid` — form field `EmergencyAddressSid` · `trunk_sid` — form field `TrunkSid` · `voice_receive_mode` — form field `VoiceReceiveMode` · `bundle_sid` — form field `BundleSid`
- **Returns (parsed)**: `ApiV2010AccountIncomingPhoneNumberIncomingPhoneNumberTollFree`
- **Returns (raw)**: `ApiResult[ApiV2010AccountIncomingPhoneNumberIncomingPhoneNumberTollFree, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `SmsFallbackMethodVariantUfzvvcOrStr` | `twilio_sdk/models/enums/sms_fallback_method_variant_ufzvvc.py` |
| `SmsMethodVariantEemfnwOrStr` | `twilio_sdk/models/enums/sms_method_variant_eemfnw.py` |
| `StatusCallbackMethodVariantSsrqoeOrStr` | `twilio_sdk/models/enums/status_callback_method_variant_ssrqoe.py` |
| `VoiceFallbackMethodVariantVdnibmOrStr` | `twilio_sdk/models/enums/voice_fallback_method_variant_vdnibm.py` |
| `VoiceMethodVariantUymmjmOrStr` | `twilio_sdk/models/enums/voice_method_variant_uymmjm.py` |
| `IncomingPhoneNumberTollFreeEnumEmergencyStatusOrStr` | `twilio_sdk/models/enums/incoming_phone_number_toll_free_enum_emergency_status.py` |
| `IncomingPhoneNumberTollFreeEnumVoiceReceiveModeOrStr` | `twilio_sdk/models/enums/incoming_phone_number_toll_free_enum_voice_receive_mode.py` |
| `ApiV2010AccountIncomingPhoneNumberIncomingPhoneNumberTollFree` | `twilio_sdk/models/api_v2010_account_incoming_phone_number_incoming_phone_number_toll_free.py` |

### client.api20100401_incoming_phone_number_toll_free.list_incoming_phone_number_toll_free

- **Route**: `GET /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers/TollFree.json`
- **Auth**: `account_sid_auth_token`
- **Server**: `default`
- **Signature**: `def list_incoming_phone_number_toll_free(account_sid: str, *, beta: bool | None = None, friendly_name: str | None = None, phone_number: str | None = None, origin: str | None = None, page_size: int | None = None, page: int | None = None, page_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_sid`
- **Params**: `account_sid` — path `AccountSid` · `beta` — query `Beta` · `friendly_name` — query `FriendlyName` · `phone_number` — query `PhoneNumber` · `origin` — query `Origin` · `page_size` — query `PageSize` · `page` — query `Page` · `page_token` — query `PageToken`
- **Returns (parsed)**: `ListIncomingPhoneNumberTollFreeResponse`
- **Returns (raw)**: `ApiResult[ListIncomingPhoneNumberTollFreeResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ListIncomingPhoneNumberTollFreeResponse` | `twilio_sdk/models/list_incoming_phone_number_toll_free_response.py` |

