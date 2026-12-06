from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_offer_payment_succeeded_request import DataOfferPaymentSucceededRequest, DataOfferPaymentSucceededRequestDict
from .request_with_source_as_source import RequestWithSourceAsSource, RequestWithSourceAsSourceDict


class OfferPaymentSucceededRequest(SdkBaseModel):
    id: str
    """Unique id of this webhook event (whevt_…). The same on every retry and resend: use it to ignore duplicates."""

    object_: Literal["webhook_event"] = Field(default="webhook_event", alias="object")
    type_: Literal["offer.payment_succeeded"] = Field(default="offer.payment_succeeded", alias="type")
    created: int
    """When the change happened, in Unix seconds. Events can arrive out of order: use this to order them."""

    livemode: bool
    """true for a LIVE endpoint, false for TEST."""

    version: Literal[1] = 1
    """Payload version."""

    test: Optional[bool] = UNSET
    """Present and true only on a message sent with Send test event."""

    data: DataOfferPaymentSucceededRequest
    request: RequestWithSourceAsSource


class OfferPaymentSucceededRequestDict(TypedDict):
    id: str
    object_: Literal["webhook_event"]
    type_: Literal["offer.payment_succeeded"]
    created: int
    livemode: bool
    version: Literal[1]
    test: NotRequired[bool]
    data: DataOfferPaymentSucceededRequestDict
    request: RequestWithSourceAsSourceDict
