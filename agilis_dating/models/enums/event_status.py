from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventStatus(str, Enum):
    UPCOMING = "upcoming"
    SCHEDULED = "scheduled"
    RESCHEDULED = "rescheduled"
    CANCELLED = "cancelled"
    ENDED = "ended"

    __str__ = str.__str__


EventStatusOrStr: TypeAlias = Annotated[EventStatus | str, open_enum_validator(EventStatus)]
