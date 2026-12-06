from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.enabled_event import EnabledEventOrStr


class WebhookEndpointsRequest(SdkBaseModel):
    url: str
    """Where to send events: an ``https://`` address with a host name (not an IP address), on the standard port 443,
    that resolves to a public internet address. Up to 2,048 characters."""

    enabled_events: list[EnabledEventOrStr]
    """The event types to send, or ``["*"]`` for all, including types added later. See `Webhooks
    <https://www.agilis.dating/api-doc#webhooksSection>`__ for the list."""

    description: Optional[str] = UNSET
    """Optional. What the endpoint is for, up to 255 characters."""


class WebhookEndpointsRequestDict(TypedDict):
    url: str
    enabled_events: list[EnabledEventOrStr]
    description: NotRequired[str]
