<!-- Generated file — do not edit; regenerated with the SDK. -->

# NumbersV3HostedNumbersHostedNumberOrderApi — operations

Accessor: `client.numbers_v3_hosted_numbers_hosted_number_order_api` · Source: `twilio_sdk/apis/numbers_v3_hosted_numbers_hosted_number_order_api.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.numbers_v3_hosted_numbers_hosted_number_order_api.create_hosted_numbers_hosted_number_order

- **Route**: `POST /v3/HostedNumbers/HostedNumberOrders`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_numbers`
- **Signature**: `def create_hosted_numbers_hosted_number_order(phone_number: str, sms_capability: bool, *, account_sid: str | None = None, friendly_name: str | None = None, unique_name: str | None = None, cc_emails: list[str] | None = None, sms_url: str | None = None, sms_method: SmsMethodTwilioNumbersOrStr | None = None, sms_fallback_url: str | None = None, sms_fallback_method: SmsFallbackMethodTwilioNumbersOrStr | None = None, status_callback_url: str | None = None, status_callback_method: StatusCallbackMethodTwilioNumbersOrStr | None = None, sms_application_sid: str | None = None, address_sid: str | None = None, email: str | None = None, verification_type: HostedNumberOrderEnumVerificationTypeTwilioNumbersPhonebillOrStr | None = None, verification_document_sid: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `phone_number`, `sms_capability`
- **Params**: `phone_number` — form field `phoneNumber` · `sms_capability` — form field `smsCapability` · `account_sid` — form field `accountSid` · `friendly_name` — form field `friendlyName` · `unique_name` — form field `uniqueName` · `cc_emails` — form field `ccEmails` · `sms_url` — form field `smsUrl` · `sms_method` — form field `smsMethod` · `sms_fallback_url` — form field `smsFallbackUrl` · `sms_fallback_method` — form field `smsFallbackMethod` · `status_callback_url` — form field `statusCallbackUrl` · `status_callback_method` — form field `statusCallbackMethod` · `sms_application_sid` — form field `smsApplicationSid` · `address_sid` — form field `addressSid` · `email` — form field · `verification_type` — form field `verificationType` · `verification_document_sid` — form field `verificationDocumentSid`
- **Returns (parsed)**: `NumbersV3HostedNumbersHostedNumberOrder`
- **Returns (raw)**: `ApiResult[NumbersV3HostedNumbersHostedNumberOrder, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `SmsMethodTwilioNumbersOrStr` | `twilio_sdk/models/enums/sms_method_twilio_numbers.py` |
| `SmsFallbackMethodTwilioNumbersOrStr` | `twilio_sdk/models/enums/sms_fallback_method_twilio_numbers.py` |
| `StatusCallbackMethodTwilioNumbersOrStr` | `twilio_sdk/models/enums/status_callback_method_twilio_numbers.py` |
| `HostedNumberOrderEnumVerificationTypeTwilioNumbersPhonebillOrStr` | `twilio_sdk/models/enums/hosted_number_order_enum_verification_type_twilio_numbers_phonebill.py` |
| `NumbersV3HostedNumbersHostedNumberOrder` | `twilio_sdk/models/numbers_v3_hosted_numbers_hosted_number_order.py` |

