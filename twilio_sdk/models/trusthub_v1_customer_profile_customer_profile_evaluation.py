from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.customer_profile_evaluation_enum_status import CustomerProfileEvaluationEnumStatusOrStr


class TrusthubV1CustomerProfileCustomerProfileEvaluation(SdkBaseModel):
    sid: OptionalNullable[str] = UNSET
    """The unique string that identifies the Evaluation resource."""

    account_sid: OptionalNullable[str] = UNSET
    """The SID of the `Account <https://www.twilio.com/docs/iam/api/account>`__ that created the customer_profile
    resource."""

    policy_sid: OptionalNullable[str] = UNSET
    """The unique string of a policy that is associated to the customer_profile resource."""

    customer_profile_sid: OptionalNullable[str] = UNSET
    """The unique string that we created to identify the customer_profile resource."""

    status: Optional[CustomerProfileEvaluationEnumStatusOrStr] = UNSET
    """The compliance status of the Evaluation resource."""

    results: OptionalNullable[list[Any]] = UNSET
    """The results of the Evaluation which includes the valid and invalid attributes."""

    date_created: OptionalNullable[RFC3339DateTime] = UNSET
    url: OptionalNullable[str] = UNSET


class TrusthubV1CustomerProfileCustomerProfileEvaluationDict(TypedDict):
    sid: NotRequired[str | None]
    account_sid: NotRequired[str | None]
    policy_sid: NotRequired[str | None]
    customer_profile_sid: NotRequired[str | None]
    status: NotRequired[CustomerProfileEvaluationEnumStatusOrStr]
    results: NotRequired[list[Any] | None]
    date_created: NotRequired[RFC3339DateTime | None]
    url: NotRequired[str | None]
