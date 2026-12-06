from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnvironmentListEvents(str, Enum):
    TEST = "test"
    LIVE = "live"
    TEST2 = "TEST"
    LIVE2 = "LIVE"

    __str__ = str.__str__


EnvironmentListEventsOrStr: TypeAlias = Annotated[
    EnvironmentListEvents | str, open_enum_validator(EnvironmentListEvents)
]
