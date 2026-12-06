from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .category import Category, CategoryDict


class EventCategoriesResponse(SdkBaseModel):
    categories: Optional[list[Category]] = UNSET


class EventCategoriesResponseDict(TypedDict):
    categories: NotRequired[list[CategoryDict]]
