from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebhookEventsResendRequest(SdkBaseModel):
    endpoint_id: Optional[str] = UNSET
    """Send to this endpoint only, including one the event did not go to at first. Omit to send to every endpoint it
    went to."""


class WebhookEventsResendRequestDict(TypedDict):
    endpoint_id: NotRequired[str]
