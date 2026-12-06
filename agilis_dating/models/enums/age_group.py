from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgeGroup(str, Enum):
    _18_24 = "18-24"
    _25_34 = "25-34"
    _35_44 = "35-44"
    _45_54 = "45-54"
    _55_64 = "55-64"
    _65 = "65+"

    __str__ = str.__str__


AgeGroupOrStr: TypeAlias = Annotated[AgeGroup | str, open_enum_validator(AgeGroup)]
