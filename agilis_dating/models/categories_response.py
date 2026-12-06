from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .category import Category, CategoryDict


class CategoriesResponse(SdkBaseModel):
    categories: Optional[list[Category]] = UNSET


class CategoriesResponseDict(TypedDict):
    categories: NotRequired[list[CategoryDict]]
