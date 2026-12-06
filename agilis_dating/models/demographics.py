from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .clicks import Clicks, ClicksDict
from .views import Views, ViewsDict


class Demographics(SdkBaseModel):
    """Views and clicks in the period by age group and gender, the split the Ad Portal shows. **To protect members, a
    group with fewer than 5 views (or clicks) is hidden**, exactly as in the Ad Portal and its exports."""

    min_group_size: Optional[int] = UNSET
    """The smallest group that is shown: ``5`` views (or clicks). A group of 1 to 4 is hidden; a group of 0 is shown as
    0."""

    views: Optional[Views] = UNSET
    clicks: Optional[Clicks] = UNSET


class DemographicsDict(TypedDict):
    min_group_size: NotRequired[int]
    views: NotRequired[ViewsDict]
    clicks: NotRequired[ClicksDict]
