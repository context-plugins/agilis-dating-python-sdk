from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data import Data, DataDict
from .delivery_datum import DeliveryDatum, DeliveryDatumDict
from .request import Request, RequestDict


class DatumWebhookEventsResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    created: Optional[int] = UNSET
    livemode: Optional[bool] = UNSET
    test: Optional[bool] = UNSET
    data: Optional[Data] = UNSET
    request: Optional[Request] = UNSET
    deliveries: Optional[list[DeliveryDatum]] = UNSET


class DatumWebhookEventsResponseDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[str]
    created: NotRequired[int]
    livemode: NotRequired[bool]
    test: NotRequired[bool]
    data: NotRequired[DataDict]
    request: NotRequired[RequestDict]
    deliveries: NotRequired[list[DeliveryDatumDict]]
