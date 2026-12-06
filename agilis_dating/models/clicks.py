from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .by_gender import ByGender, ByGenderDict
from .group import Group, GroupDict


class Clicks(SdkBaseModel):
    total: Optional[int] = UNSET
    """The total over the groups shown. It is usually lower than ``metrics``: members whose age or gender isn't known,
    and hidden groups, are counted in ``metrics`` and ``by_day`` but in no group."""

    has_hidden_groups: Optional[bool] = UNSET
    """``true`` when at least one group is hidden."""

    by_gender: Optional[list[ByGender]] = UNSET
    """Each gender's total over the groups shown, as ``{gender, count}``. Hidden groups are left out, so they can't be
    worked out by subtraction."""

    groups: Optional[list[Group]] = UNSET
    """Every age group and gender, always 18 entries in the same order: age groups ``18-24``, ``25-34``, ``35-44``,
    ``45-54``, ``55-64`` and ``65+``, each with ``Female``, ``Male`` and ``Non-binary``."""


class ClicksDict(TypedDict):
    total: NotRequired[int]
    has_hidden_groups: NotRequired[bool]
    by_gender: NotRequired[list[ByGenderDict]]
    groups: NotRequired[list[GroupDict]]
