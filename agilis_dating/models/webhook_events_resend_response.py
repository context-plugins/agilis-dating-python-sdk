from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delivery import Delivery, DeliveryDict


class WebhookEventsResendResponse(SdkBaseModel):
    return_code: Optional[str] = UNSET
    webhook_event_id: Optional[str] = UNSET
    deliveries: Optional[list[Delivery]] = UNSET


class WebhookEventsResendResponseDict(TypedDict):
    return_code: NotRequired[str]
    webhook_event_id: NotRequired[str]
    deliveries: NotRequired[list[DeliveryDict]]
