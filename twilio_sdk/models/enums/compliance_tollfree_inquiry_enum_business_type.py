from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComplianceTollfreeInquiryEnumBusinessType(str, Enum):
    """Type of Business."""

    PRIVATE_PROFIT = "PRIVATE_PROFIT"
    PUBLIC_PROFIT = "PUBLIC_PROFIT"
    NON_PROFIT = "NON_PROFIT"
    SOLE_PROPRIETOR = "SOLE_PROPRIETOR"
    GOVERNMENT = "GOVERNMENT"

    __str__ = str.__str__


ComplianceTollfreeInquiryEnumBusinessTypeOrStr: TypeAlias = Annotated[
    ComplianceTollfreeInquiryEnumBusinessType | str, open_enum_validator(ComplianceTollfreeInquiryEnumBusinessType)
]
