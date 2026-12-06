from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BalanceTestFundsResponse(SdkBaseModel):
    return_code: Optional[str] = UNSET
    amount_added: Optional[int] = UNSET
    """What was added, in ``currency``."""

    currency: Optional[str] = UNSET
    """Your organisation's billing currency."""

    balance: Optional[int] = UNSET
    """Your own TEST balance after the addition."""

    organisation_balance: Optional[int] = UNSET
    """Your organisation's TEST balance (everyone's balances added together) after the addition."""

    message: Optional[str] = UNSET
    """Always "Test funds added. Nothing was charged."
    """


class BalanceTestFundsResponseDict(TypedDict):
    return_code: NotRequired[str]
    amount_added: NotRequired[int]
    currency: NotRequired[str]
    balance: NotRequired[int]
    organisation_balance: NotRequired[int]
    message: NotRequired[str]
