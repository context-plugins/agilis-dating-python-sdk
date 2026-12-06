from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.age_group import AgeGroupOrStr
from .enums.gender import GenderOrStr


class Group(SdkBaseModel):
    age_group: Optional[AgeGroupOrStr] = UNSET
    gender: Optional[GenderOrStr] = UNSET
    count: OptionalNullable[int] = UNSET
    """Views (or clicks) from members in this group. ``null`` when the group is hidden: the number is never sent."""

    hidden: Optional[bool] = UNSET
    """``true`` when the group had 1 to 4 views (or clicks) and is hidden."""


class GroupDict(TypedDict):
    age_group: NotRequired[AgeGroupOrStr]
    gender: NotRequired[GenderOrStr]
    count: NotRequired[int | None]
    hidden: NotRequired[bool]
