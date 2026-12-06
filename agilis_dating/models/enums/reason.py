from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Reason(str, Enum):
    """declined: the card was declined (the payer can try again); failed: the payment failed; expired: the payment link
    expired."""

    DECLINED = "declined"
    FAILED = "failed"
    EXPIRED = "expired"

    __str__ = str.__str__


ReasonOrStr: TypeAlias = Annotated[Reason | str, open_enum_validator(Reason)]
