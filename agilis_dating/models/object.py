from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.for_model import ForModelOrStr


class Object(SdkBaseModel):
    """The invoice. Download it from the Ad Portal's Invoices page."""

    invoice_number: Optional[str] = UNSET
    invoice_date: OptionalNullable[RFC3339DateTime] = UNSET
    for_: Optional[ForModelOrStr] = Field(default=UNSET, alias="for")
    offer_id: OptionalNullable[int] = UNSET
    event_id: OptionalNullable[int] = UNSET
    amount: OptionalNullable[float] = UNSET
    """Excluding VAT."""

    currency: OptionalNullable[str] = UNSET
    ad_portal_url: Optional[str] = UNSET


class ObjectDict(TypedDict):
    invoice_number: NotRequired[str]
    invoice_date: NotRequired[RFC3339DateTime | None]
    for_: NotRequired[ForModelOrStr]
    offer_id: NotRequired[int | None]
    event_id: NotRequired[int | None]
    amount: NotRequired[float | None]
    currency: NotRequired[str | None]
    ad_portal_url: NotRequired[str]
