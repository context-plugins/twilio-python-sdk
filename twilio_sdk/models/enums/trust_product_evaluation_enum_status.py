from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrustProductEvaluationEnumStatus(str, Enum):
    """The compliance status of the Evaluation resource."""

    COMPLIANT = "compliant"
    NONCOMPLIANT = "noncompliant"

    __str__ = str.__str__


TrustProductEvaluationEnumStatusOrStr: TypeAlias = Annotated[
    TrustProductEvaluationEnumStatus | str, open_enum_validator(TrustProductEvaluationEnumStatus)
]
