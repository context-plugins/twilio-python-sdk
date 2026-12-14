from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.authenticator_attachment_config import AuthenticatorAttachmentConfigOrStr
from .enums.discoverable_credentials import DiscoverableCredentialsOrStr
from .enums.user_verification import UserVerificationOrStr
from .relying_party import RelyingParty, RelyingPartyDict


class ConfigModel(SdkBaseModel):
    relying_party: Optional[RelyingParty] = UNSET
    """Contains the information of the party requesting the user for authentication"""

    authenticator_attachment: Optional[AuthenticatorAttachmentConfigOrStr] = UNSET
    discoverable_credentials: Optional[DiscoverableCredentialsOrStr] = UNSET
    user_verification: Optional[UserVerificationOrStr] = UNSET


class ConfigModelDict(TypedDict):
    relying_party: NotRequired[RelyingPartyDict]
    authenticator_attachment: NotRequired[AuthenticatorAttachmentConfigOrStr]
    discoverable_credentials: NotRequired[DiscoverableCredentialsOrStr]
    user_verification: NotRequired[UserVerificationOrStr]
