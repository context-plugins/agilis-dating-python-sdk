from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class WebhookEndpointsTestRequest(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """The event type to send. Default ``offer.created``."""


class WebhookEndpointsTestRequestDict(TypedDict):
    type_: NotRequired[TypeOrStr]
