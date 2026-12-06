from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentMethod(str, Enum):
    """``B`` — pay from your balance. Payment by Stripe link is not available for events."""

    B = "B"

    __str__ = str.__str__


PaymentMethodOrStr: TypeAlias = Annotated[PaymentMethod | str, open_enum_validator(PaymentMethod)]
