from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomerProfileEvaluationEnumStatus(str, Enum):
    """The compliance status of the Evaluation resource."""

    COMPLIANT = "compliant"
    NONCOMPLIANT = "noncompliant"

    __str__ = str.__str__


CustomerProfileEvaluationEnumStatusOrStr: TypeAlias = Annotated[
    CustomerProfileEvaluationEnumStatus | str, open_enum_validator(CustomerProfileEvaluationEnumStatus)
]
