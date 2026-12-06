from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delivery import Delivery, DeliveryDict


class WebhookEndpointsTestResponse(SdkBaseModel):
    return_code: Optional[str] = UNSET
    webhook_event_id: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    test: Optional[bool] = UNSET
    delivery: Optional[Delivery] = UNSET


class WebhookEndpointsTestResponseDict(TypedDict):
    return_code: NotRequired[str]
    webhook_event_id: NotRequired[str]
    type_: NotRequired[str]
    test: NotRequired[bool]
    delivery: NotRequired[DeliveryDict]
