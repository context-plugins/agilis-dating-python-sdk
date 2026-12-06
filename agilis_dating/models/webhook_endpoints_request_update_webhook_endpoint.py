from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.enabled_event import EnabledEventOrStr
from .enums.status import StatusOrStr


class WebhookEndpointsRequestUpdateWebhookEndpoint(SdkBaseModel):
    url: Optional[str] = UNSET
    """Where to send events: an ``https://`` address with a host name (not an IP address), on the standard port 443,
    that resolves to a public internet address. Up to 2,048 characters."""

    enabled_events: Optional[list[EnabledEventOrStr]] = UNSET
    """The event types to send, or ``["*"]`` for all, including types added later. See `Webhooks
    <https://www.agilis.dating/api-doc#webhooksSection>`__ for the list."""

    description: Optional[str] = UNSET
    """Up to 255 characters, or ``null`` to clear it."""

    status: Optional[StatusOrStr] = UNSET
    """``disabled`` stops sending events to it; ``enabled`` starts again."""


class WebhookEndpointsRequestUpdateWebhookEndpointDict(TypedDict):
    url: NotRequired[str]
    enabled_events: NotRequired[list[EnabledEventOrStr]]
    description: NotRequired[str]
    status: NotRequired[StatusOrStr]
