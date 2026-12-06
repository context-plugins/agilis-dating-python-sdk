from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ForModel(str, Enum):
    OFFER = "offer"
    EVENT = "event"
    TOP_UP = "top_up"

    __str__ = str.__str__


ForModelOrStr: TypeAlias = Annotated[ForModel | str, open_enum_validator(ForModel)]
