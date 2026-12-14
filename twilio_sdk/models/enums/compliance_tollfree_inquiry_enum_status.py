from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComplianceTollfreeInquiryEnumStatus(str, Enum):
    PENDING_REVIEW = "PENDING_REVIEW"
    IN_REVIEW = "IN_REVIEW"
    TWILIO_APPROVED = "TWILIO_APPROVED"
    TWILIO_REJECTED = "TWILIO_REJECTED"

    __str__ = str.__str__


ComplianceTollfreeInquiryEnumStatusOrStr: TypeAlias = Annotated[
    ComplianceTollfreeInquiryEnumStatus | str, open_enum_validator(ComplianceTollfreeInquiryEnumStatus)
]
