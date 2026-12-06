from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Interval(str, Enum):
    _24H = "24h"
    _7D = "7d"
    _30D = "30d"
    _60D = "60d"
    _90D = "90d"
    ALL = "all"

    __str__ = str.__str__


IntervalOrStr: TypeAlias = Annotated[Interval | str, open_enum_validator(Interval)]
