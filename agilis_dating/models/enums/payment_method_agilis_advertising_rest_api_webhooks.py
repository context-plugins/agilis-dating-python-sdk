from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentMethodAgilisAdvertisingRestApiWebhooks(str, Enum):
    """B: paid from your balance. E: awaiting payment by Stripe link."""

    B = "B"
    E = "E"

    __str__ = str.__str__


PaymentMethodAgilisAdvertisingRestApiWebhooksOrStr: TypeAlias = Annotated[
    PaymentMethodAgilisAdvertisingRestApiWebhooks | str,
    open_enum_validator(PaymentMethodAgilisAdvertisingRestApiWebhooks),
]
