from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..messaging_v1_service_us_app_to_person import MessagingV1ServiceUsAppToPerson, MessagingV1ServiceUsAppToPersonDict
from ..messaging_v1_service_us_app_to_person_v2 import (
    MessagingV1ServiceUsAppToPersonV2,
    MessagingV1ServiceUsAppToPersonV2Dict,
)

MessagingV1ServiceUsAppToPersonResponse: TypeAlias = Annotated[
    MessagingV1ServiceUsAppToPersonV2 | MessagingV1ServiceUsAppToPerson | Unknown, Field(union_mode="left_to_right")
]

MessagingV1ServiceUsAppToPersonResponseDict: TypeAlias = (
    MessagingV1ServiceUsAppToPersonV2Dict | MessagingV1ServiceUsAppToPersonDict
)
