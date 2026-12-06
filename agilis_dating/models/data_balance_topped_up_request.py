from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataBalanceToppedUpRequest(SdkBaseModel):
    object_: str | None = Field(alias="object")
    amount_added: Optional[float] = UNSET
    """Added to your balance, promotional credit included."""

    of_which_promo_credit: Optional[float] = UNSET
    """The part of amount_added that is promotional credit."""

    currency: Optional[str] = UNSET
    """ISO 4217 code of the amounts, your billing currency. Example: GBP"""

    balance: Optional[float] = UNSET
    """Your Organisation balance (everyone's balances added together) after the top-up."""


class DataBalanceToppedUpRequestDict(TypedDict):
    object_: str | None
    amount_added: NotRequired[float]
    of_which_promo_credit: NotRequired[float]
    currency: NotRequired[str]
    balance: NotRequired[float]
