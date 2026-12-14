from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PoliciesEnumEndUserType(str, Enum):
    INDIVIDUAL = "individual"
    BUSINESS = "business"

    __str__ = str.__str__


PoliciesEnumEndUserTypeOrStr: TypeAlias = Annotated[
    PoliciesEnumEndUserType | str, open_enum_validator(PoliciesEnumEndUserType)
]
