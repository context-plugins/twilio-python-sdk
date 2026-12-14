from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_model import BadRequestModel
from ..models.conflict_model import ConflictModel
from ..models.internal_server_error_model import InternalServerErrorModel
from ..models.not_found_model import NotFoundModel
from ..models.service_unavailable_model import ServiceUnavailableModel
from ..models.too_many_requests_model import TooManyRequestsModel

CreateParticipantInConversationErrorBody: TypeAlias = (
    BadRequestModel
    | NotFoundModel
    | ConflictModel
    | TooManyRequestsModel
    | InternalServerErrorModel
    | ServiceUnavailableModel
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateParticipantInConversationError:
    def map(self, status_code: int, content: bytes) -> CreateParticipantInConversationErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestModel](content)
            case 404:
                return decode_json[NotFoundModel](content)
            case 409:
                return decode_json[ConflictModel](content)
            case 429:
                return decode_json[TooManyRequestsModel](content)
            case 500:
                return decode_json[InternalServerErrorModel](content)
            case 503:
                return decode_json[ServiceUnavailableModel](content)
            case _:
                return RawError(status_code, content)


create_participant_in_conversation_error_mapper: Final[
    ErrorMapper[CreateParticipantInConversationErrorBody]
] = _CreateParticipantInConversationError()
