from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataBalanceLowRequest(SdkBaseModel):
    object_: str | None = Field(alias="object")
    balance: Optional[float] = UNSET
    """Your Organisation balance (everyone's balances added together) now."""

    alert_amount: Optional[float] = UNSET
    """The alert amount set in Settings."""

    currency: Optional[str] = UNSET
    """ISO 4217 code of the amounts, your billing currency. Example: GBP"""


class DataBalanceLowRequestDict(TypedDict):
    object_: str | None
    balance: NotRequired[float]
    alert_amount: NotRequired[float]
    currency: NotRequired[str]
