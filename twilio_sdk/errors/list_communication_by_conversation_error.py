from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_model import BadRequestModel
from ..models.internal_server_error_model import InternalServerErrorModel
from ..models.not_found_model import NotFoundModel
from ..models.service_unavailable_model import ServiceUnavailableModel
from ..models.too_many_requests_model import TooManyRequestsModel

ListCommunicationByConversationErrorBody: TypeAlias = (
    BadRequestModel
    | NotFoundModel
    | TooManyRequestsModel
    | InternalServerErrorModel
    | ServiceUnavailableModel
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListCommunicationByConversationError:
    def map(self, status_code: int, content: bytes) -> ListCommunicationByConversationErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestModel](content)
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


list_communication_by_conversation_error_mapper: Final[
    ErrorMapper[ListCommunicationByConversationErrorBody]
] = _ListCommunicationByConversationError()
