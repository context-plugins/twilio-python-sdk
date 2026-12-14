<!-- Generated file — do not edit; regenerated with the SDK. -->

# MessagingV1TollfreeVerificationApi — operations

Accessor: `client.messaging_v1_tollfree_verification_api` · Source: `twilio_sdk/apis/messaging_v1_tollfree_verification_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.messaging_v1_tollfree_verification_api.create_tollfree_verification

- **Route**: `POST /v1/Tollfree/Verifications`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_messaging`
- **Signature**: `def create_tollfree_verification(business_name: str, business_website: str, notification_email: str, use_case_categories: list[TollfreeVerificationEnumUseCaseCategoryOrStr] | None, use_case_summary: str, production_message_sample: str, opt_in_image_urls: list[str], opt_in_type: TollfreeVerificationEnumOptInTypeOrStr, message_volume: str, tollfree_phone_number_sid: str, *, customer_profile_sid: str | None = None, business_street_address: str | None = None, business_street_address2: str | None = None, business_city: str | None = None, business_state_province_region: str | None = None, business_postal_code: str | None = None, business_country: str | None = None, additional_information: str | None = None, business_contact_first_name: str | None = None, business_contact_last_name: str | None = None, business_contact_email: str | None = None, business_contact_phone: str | None = None, external_reference_id: str | None = None, business_registration_number: str | None = None, business_registration_authority: TollfreeVerificationEnumBusinessRegistrationAuthorityOrStr | None = None, business_registration_country: str | None = None, business_type: TollfreeVerificationEnumBusinessTypeOrStr | None = None, business_registration_phone_number: str | None = None, doing_business_as: str | None = None, opt_in_confirmation_message: str | None = None, help_message_sample: str | None = None, privacy_policy_url: str | None = None, terms_and_conditions_url: str | None = None, age_gated_content: bool | None = None, opt_in_keywords: list[str] | None = None, vetting_provider: TollfreeVerificationEnumVettingProviderOrStr | None = None, vetting_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `business_name`, `business_website`, `notification_email`, `use_case_categories`, `use_case_summary`, `production_message_sample`, `opt_in_image_urls`, `opt_in_type`, `message_volume`, `tollfree_phone_number_sid`
- **Params**: `business_name` — form field `BusinessName` · `business_website` — form field `BusinessWebsite` · `notification_email` — form field `NotificationEmail` · `use_case_categories` — form field `UseCaseCategories` · `use_case_summary` — form field `UseCaseSummary` · `production_message_sample` — form field `ProductionMessageSample` · `opt_in_image_urls` — form field `OptInImageUrls` · `opt_in_type` — form field `OptInType` · `message_volume` — form field `MessageVolume` · `tollfree_phone_number_sid` — form field `TollfreePhoneNumberSid` · `customer_profile_sid` — form field `CustomerProfileSid` · `business_street_address` — form field `BusinessStreetAddress` · `business_street_address2` — form field `BusinessStreetAddress2` · `business_city` — form field `BusinessCity` · `business_state_province_region` — form field `BusinessStateProvinceRegion` · `business_postal_code` — form field `BusinessPostalCode` · `business_country` — form field `BusinessCountry` · `additional_information` — form field `AdditionalInformation` · `business_contact_first_name` — form field `BusinessContactFirstName` · `business_contact_last_name` — form field `BusinessContactLastName` · `business_contact_email` — form field `BusinessContactEmail` · `business_contact_phone` — form field `BusinessContactPhone` · `external_reference_id` — form field `ExternalReferenceId` · `business_registration_number` — form field `BusinessRegistrationNumber` · `business_registration_authority` — form field `BusinessRegistrationAuthority` · `business_registration_country` — form field `BusinessRegistrationCountry` · `business_type` — form field `BusinessType` · `business_registration_phone_number` — form field `BusinessRegistrationPhoneNumber` · `doing_business_as` — form field `DoingBusinessAs` · `opt_in_confirmation_message` — form field `OptInConfirmationMessage` · `help_message_sample` — form field `HelpMessageSample` · `privacy_policy_url` — form field `PrivacyPolicyUrl` · `terms_and_conditions_url` — form field `TermsAndConditionsUrl` · `age_gated_content` — form field `AgeGatedContent` · `opt_in_keywords` — form field `OptInKeywords` · `vetting_provider` — form field `VettingProvider` · `vetting_id` — form field `VettingId`
- **Returns (parsed)**: `MessagingV1TollfreeVerification`
- **Returns (raw)**: `ApiResult[MessagingV1TollfreeVerification, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `TollfreeVerificationEnumUseCaseCategoryOrStr` | `twilio_sdk/models/enums/tollfree_verification_enum_use_case_category.py` |
| `TollfreeVerificationEnumOptInTypeOrStr` | `twilio_sdk/models/enums/tollfree_verification_enum_opt_in_type.py` |
| `TollfreeVerificationEnumBusinessRegistrationAuthorityOrStr` | `twilio_sdk/models/enums/tollfree_verification_enum_business_registration_authority.py` |
| `TollfreeVerificationEnumBusinessTypeOrStr` | `twilio_sdk/models/enums/tollfree_verification_enum_business_type.py` |
| `TollfreeVerificationEnumVettingProviderOrStr` | `twilio_sdk/models/enums/tollfree_verification_enum_vetting_provider.py` |
| `MessagingV1TollfreeVerification` | `twilio_sdk/models/messaging_v1_tollfree_verification.py` |

### client.messaging_v1_tollfree_verification_api.delete_tollfree_verification

- **Route**: `DELETE /v1/Tollfree/Verifications/{Sid}`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_messaging`
- **Signature**: `def delete_tollfree_verification(sid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sid`
- **Params**: `sid` — path `Sid`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

### client.messaging_v1_tollfree_verification_api.fetch_tollfree_verification

- **Route**: `GET /v1/Tollfree/Verifications/{Sid}`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_messaging`
- **Signature**: `def fetch_tollfree_verification(sid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sid`
- **Params**: `sid` — path `Sid`
- **Returns (parsed)**: `MessagingV1TollfreeVerification`
- **Returns (raw)**: `ApiResult[MessagingV1TollfreeVerification, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `MessagingV1TollfreeVerification` | `twilio_sdk/models/messaging_v1_tollfree_verification.py` |

### client.messaging_v1_tollfree_verification_api.list_tollfree_verification

- **Route**: `GET /v1/Tollfree/Verifications`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_messaging`
- **Signature**: `def list_tollfree_verification(*, tollfree_phone_number_sid: str | None = None, status: TollfreeVerificationEnumStatusOrStr | None = None, external_reference_id: str | None = None, include_sub_accounts: bool | None = None, page_size: int | None = None, page: int | None = None, page_token: str | None = None, trust_product_sid: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `tollfree_phone_number_sid` — query `TollfreePhoneNumberSid` · `status` — query `Status` · `external_reference_id` — query `ExternalReferenceId` · `include_sub_accounts` — query `IncludeSubAccounts` · `page_size` — query `PageSize` · `page` — query `Page` · `page_token` — query `PageToken` · `trust_product_sid` — query `TrustProductSid`
- **Returns (parsed)**: `ListTollfreeVerificationResponse`
- **Returns (raw)**: `ApiResult[ListTollfreeVerificationResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `TollfreeVerificationEnumStatusOrStr` | `twilio_sdk/models/enums/tollfree_verification_enum_status.py` |
| `ListTollfreeVerificationResponse` | `twilio_sdk/models/list_tollfree_verification_response.py` |

### client.messaging_v1_tollfree_verification_api.update_tollfree_verification

- **Route**: `POST /v1/Tollfree/Verifications/{Sid}`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_messaging`
- **Signature**: `def update_tollfree_verification(sid: str, *, business_name: str | None = None, business_website: str | None = None, notification_email: str | None = None, use_case_categories: list[TollfreeVerificationEnumUseCaseCategoryOrStr] | None = None, use_case_summary: str | None = None, production_message_sample: str | None = None, opt_in_image_urls: list[str] | None = None, opt_in_type: TollfreeVerificationEnumOptInTypeOrStr | None = None, message_volume: str | None = None, business_street_address: str | None = None, business_street_address2: str | None = None, business_city: str | None = None, business_state_province_region: str | None = None, business_postal_code: str | None = None, business_country: str | None = None, additional_information: str | None = None, business_contact_first_name: str | None = None, business_contact_last_name: str | None = None, business_contact_email: str | None = None, business_contact_phone: str | None = None, edit_reason: str | None = None, business_registration_number: str | None = None, business_registration_authority: TollfreeVerificationEnumBusinessRegistrationAuthorityOrStr | None = None, business_registration_country: str | None = None, business_type: TollfreeVerificationEnumBusinessTypeOrStr | None = None, business_registration_phone_number: str | None = None, doing_business_as: str | None = None, opt_in_confirmation_message: str | None = None, help_message_sample: str | None = None, privacy_policy_url: str | None = None, terms_and_conditions_url: str | None = None, age_gated_content: bool | None = None, opt_in_keywords: list[str] | None = None, vetting_provider: TollfreeVerificationEnumVettingProviderOrStr | None = None, vetting_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sid`
- **Params**: `sid` — path `Sid` · `business_name` — form field `BusinessName` · `business_website` — form field `BusinessWebsite` · `notification_email` — form field `NotificationEmail` · `use_case_categories` — form field `UseCaseCategories` · `use_case_summary` — form field `UseCaseSummary` · `production_message_sample` — form field `ProductionMessageSample` · `opt_in_image_urls` — form field `OptInImageUrls` · `opt_in_type` — form field `OptInType` · `message_volume` — form field `MessageVolume` · `business_street_address` — form field `BusinessStreetAddress` · `business_street_address2` — form field `BusinessStreetAddress2` · `business_city` — form field `BusinessCity` · `business_state_province_region` — form field `BusinessStateProvinceRegion` · `business_postal_code` — form field `BusinessPostalCode` · `business_country` — form field `BusinessCountry` · `additional_information` — form field `AdditionalInformation` · `business_contact_first_name` — form field `BusinessContactFirstName` · `business_contact_last_name` — form field `BusinessContactLastName` · `business_contact_email` — form field `BusinessContactEmail` · `business_contact_phone` — form field `BusinessContactPhone` · `edit_reason` — form field `EditReason` · `business_registration_number` — form field `BusinessRegistrationNumber` · `business_registration_authority` — form field `BusinessRegistrationAuthority` · `business_registration_country` — form field `BusinessRegistrationCountry` · `business_type` — form field `BusinessType` · `business_registration_phone_number` — form field `BusinessRegistrationPhoneNumber` · `doing_business_as` — form field `DoingBusinessAs` · `opt_in_confirmation_message` — form field `OptInConfirmationMessage` · `help_message_sample` — form field `HelpMessageSample` · `privacy_policy_url` — form field `PrivacyPolicyUrl` · `terms_and_conditions_url` — form field `TermsAndConditionsUrl` · `age_gated_content` — form field `AgeGatedContent` · `opt_in_keywords` — form field `OptInKeywords` · `vetting_provider` — form field `VettingProvider` · `vetting_id` — form field `VettingId`
- **Returns (parsed)**: `MessagingV1TollfreeVerification`
- **Returns (raw)**: `ApiResult[MessagingV1TollfreeVerification, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `TollfreeVerificationEnumUseCaseCategoryOrStr` | `twilio_sdk/models/enums/tollfree_verification_enum_use_case_category.py` |
| `TollfreeVerificationEnumOptInTypeOrStr` | `twilio_sdk/models/enums/tollfree_verification_enum_opt_in_type.py` |
| `TollfreeVerificationEnumBusinessRegistrationAuthorityOrStr` | `twilio_sdk/models/enums/tollfree_verification_enum_business_registration_authority.py` |
| `TollfreeVerificationEnumBusinessTypeOrStr` | `twilio_sdk/models/enums/tollfree_verification_enum_business_type.py` |
| `TollfreeVerificationEnumVettingProviderOrStr` | `twilio_sdk/models/enums/tollfree_verification_enum_vetting_provider.py` |
| `MessagingV1TollfreeVerification` | `twilio_sdk/models/messaging_v1_tollfree_verification.py` |

