from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomerProfileEnumEndUserType(str, Enum):
    INDIVIDUAL = "individual"
    BUSINESS = "business"

    __str__ = str.__str__


CustomerProfileEnumEndUserTypeOrStr: TypeAlias = Annotated[
    CustomerProfileEnumEndUserType | str, open_enum_validator(CustomerProfileEnumEndUserType)
]
