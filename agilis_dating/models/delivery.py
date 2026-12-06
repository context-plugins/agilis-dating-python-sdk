from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Delivery(SdkBaseModel):
    endpoint_id: Optional[str] = UNSET
    status: Optional[str] = UNSET
    attempts: Optional[int] = UNSET
    last_http_status: Optional[int] = UNSET
    last_error: Optional[Any] = UNSET
    """Can be null."""

    next_attempt_at: Optional[Any] = UNSET
    """Can be null."""

    delivered_at: Optional[str] = UNSET


class DeliveryDict(TypedDict):
    endpoint_id: NotRequired[str]
    status: NotRequired[str]
    attempts: NotRequired[int]
    last_http_status: NotRequired[int]
    last_error: NotRequired[Any]
    next_attempt_at: NotRequired[Any]
    delivered_at: NotRequired[str]
