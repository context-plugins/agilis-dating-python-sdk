from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.expires_in import ExpiresInOrStr


class WebhookEndpointsRollSecretRequest(SdkBaseModel):
    expires_in: Optional[ExpiresInOrStr] = UNSET
    """How long the old secret keeps signing. Default ``24h``. ``now`` stops it at once, for a secret that may have
    leaked."""


class WebhookEndpointsRollSecretRequestDict(TypedDict):
    expires_in: NotRequired[ExpiresInOrStr]
