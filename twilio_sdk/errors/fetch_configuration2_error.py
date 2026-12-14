from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_error_model import InternalServerErrorModel
from ..models.not_found_model import NotFoundModel
from ..models.service_unavailable_model import ServiceUnavailableModel
from ..models.too_many_requests_model import TooManyRequestsModel

FetchConfiguration2ErrorBody: TypeAlias = (
    NotFoundModel | TooManyRequestsModel | InternalServerErrorModel | ServiceUnavailableModel | RawError
)


@dataclass(frozen=True, slots=True)
class _FetchConfiguration2Error:
    def map(self, status_code: int, content: bytes) -> FetchConfiguration2ErrorBody:
        match status_code:
            case 404:
                return decode_json[NotFoundModel](content)
            case 429:
                return decode_json[TooManyRequestsModel](content)
            case 500:
                return decode_json[InternalServerErrorModel](content)
            case 503:
                return decode_json[ServiceUnavailableModel](content)
            case _:
                return RawError(status_code, content)


fetch_configuration2_error_mapper: Final[ErrorMapper[FetchConfiguration2ErrorBody]] = _FetchConfiguration2Error()
