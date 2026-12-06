from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebhookEndpointsResponseCreateWebhookEndpoint(SdkBaseModel):
    return_code: Optional[str] = UNSET
    id: Optional[str] = UNSET
    url: Optional[str] = UNSET
    description: Optional[str] = UNSET
    enabled_events: Optional[list[str]] = UNSET
    status: Optional[str] = UNSET
    livemode: Optional[bool] = UNSET
    created: Optional[str] = UNSET
    last_success_at: Optional[Any] = UNSET
    """Can be null."""

    failing_since: Optional[Any] = UNSET
    """Can be null."""

    disabled_by: Optional[Any] = UNSET
    """Can be null."""

    disabled_reason: Optional[Any] = UNSET
    """Can be null."""

    previous_secret_expires_at: Optional[Any] = UNSET
    """Can be null."""

    secret: Optional[str] = UNSET
    """The signing secret, beginning ``whsec_``. Shown only in this response and when rolled."""


class WebhookEndpointsResponseCreateWebhookEndpointDict(TypedDict):
    return_code: NotRequired[str]
    id: NotRequired[str]
    url: NotRequired[str]
    description: NotRequired[str]
    enabled_events: NotRequired[list[str]]
    status: NotRequired[str]
    livemode: NotRequired[bool]
    created: NotRequired[str]
    last_success_at: NotRequired[Any]
    failing_since: NotRequired[Any]
    disabled_by: NotRequired[Any]
    disabled_reason: NotRequired[Any]
    previous_secret_expires_at: NotRequired[Any]
    secret: NotRequired[str]
