from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrustProductEnumEndUserType(str, Enum):
    INDIVIDUAL = "individual"
    BUSINESS = "business"

    __str__ = str.__str__


TrustProductEnumEndUserTypeOrStr: TypeAlias = Annotated[
    TrustProductEnumEndUserType | str, open_enum_validator(TrustProductEnumEndUserType)
]
