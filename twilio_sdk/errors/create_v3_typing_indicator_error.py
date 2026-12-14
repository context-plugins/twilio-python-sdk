from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v3_indicators_typing_json400_error_create_v3_typing_indicator import (
    V3IndicatorsTypingJson400ErrorCreateV3TypingIndicator,
)
from ..models.v3_indicators_typing_json401_error_create_v3_typing_indicator import (
    V3IndicatorsTypingJson401ErrorCreateV3TypingIndicator,
)
from ..models.v3_indicators_typing_json403_error_create_v3_typing_indicator import (
    V3IndicatorsTypingJson403ErrorCreateV3TypingIndicator,
)

CreateV3TypingIndicatorErrorBody: TypeAlias = (
    V3IndicatorsTypingJson400ErrorCreateV3TypingIndicator
    | V3IndicatorsTypingJson401ErrorCreateV3TypingIndicator
    | V3IndicatorsTypingJson403ErrorCreateV3TypingIndicator
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateV3TypingIndicatorError:
    def map(self, status_code: int, content: bytes) -> CreateV3TypingIndicatorErrorBody:
        match status_code:
            case 400:
                return decode_json[V3IndicatorsTypingJson400ErrorCreateV3TypingIndicator](content)
            case 401:
                return decode_json[V3IndicatorsTypingJson401ErrorCreateV3TypingIndicator](content)
            case 403:
                return decode_json[V3IndicatorsTypingJson403ErrorCreateV3TypingIndicator](content)
            case _:
                return RawError(status_code, content)


create_v3_typing_indicator_error_mapper: Final[
    ErrorMapper[CreateV3TypingIndicatorErrorBody]
] = _CreateV3TypingIndicatorError()
