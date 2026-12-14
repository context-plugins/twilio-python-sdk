from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComplianceRegistrationEnumEndUserType(str, Enum):
    """The type of End User the regulation requires - can be ``Individual`` or ``Business``."""

    INDIVIDUAL = "Individual"
    BUSINESS = "Business"

    __str__ = str.__str__


ComplianceRegistrationEnumEndUserTypeOrStr: TypeAlias = Annotated[
    ComplianceRegistrationEnumEndUserType | str, open_enum_validator(ComplianceRegistrationEnumEndUserType)
]
