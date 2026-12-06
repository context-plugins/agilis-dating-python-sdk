from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnvironmentListOffers(str, Enum):
    TEST = "test"
    LIVE = "live"
    TEST2 = "TEST"
    LIVE2 = "LIVE"

    __str__ = str.__str__


EnvironmentListOffersOrStr: TypeAlias = Annotated[
    EnvironmentListOffers | str, open_enum_validator(EnvironmentListOffers)
]
