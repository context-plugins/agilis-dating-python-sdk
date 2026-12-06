from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OffersResponseDeleteOffer(SdkBaseModel):
    return_code: Optional[str] = UNSET
    message: Optional[str] = UNSET


class OffersResponseDeleteOfferDict(TypedDict):
    return_code: NotRequired[str]
    message: NotRequired[str]
