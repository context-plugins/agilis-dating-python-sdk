from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OfferStatus(str, Enum):
    AWAITING_PAYMENT = "awaiting_payment"
    ACTIVE = "active"
    PAUSED = "paused"
    ENDED = "ended"

    __str__ = str.__str__


OfferStatusOrStr: TypeAlias = Annotated[OfferStatus | str, open_enum_validator(OfferStatus)]
