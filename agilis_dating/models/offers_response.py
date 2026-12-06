from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OffersResponse(SdkBaseModel):
    return_code: Optional[str] = UNSET
    offer_id: Optional[int] = UNSET
    status: Optional[str] = UNSET
    payment_url: Optional[str] = UNSET
    currency: Optional[str] = UNSET


class OffersResponseDict(TypedDict):
    return_code: NotRequired[str]
    offer_id: NotRequired[int]
    status: NotRequired[str]
    payment_url: NotRequired[str]
    currency: NotRequired[str]
