from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Category(SdkBaseModel):
    """An Offer category, or an Event category."""

    category_id: Optional[int] = UNSET
    """Unique ID of the category. Example: ``1``"""

    category_name: Optional[str] = UNSET
    """Name of the category. Example: ``"Retail"``"""


class CategoryDict(TypedDict):
    category_id: NotRequired[int]
    category_name: NotRequired[str]
