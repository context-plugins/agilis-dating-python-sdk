from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentMethodAgilisAdvertisingRestApiOffers(str, Enum):
    """``E`` = Stripe payment link by email; ``B`` = deduct from your own balance: the balance of the person who owns
    the API key, in the offer's mode (TEST and LIVE balances are separate). The Organisation balance in the Ad Portal is
    everyone's balances added together, not a shared wallet. For ``E``, an organisation registered in the UK is charged
    VAT at 20% on top, as a separate line on the Stripe payment page. The offer's price and balance stay net of VAT."""

    E = "E"
    B = "B"

    __str__ = str.__str__


PaymentMethodAgilisAdvertisingRestApiOffersOrStr: TypeAlias = Annotated[
    PaymentMethodAgilisAdvertisingRestApiOffers | str, open_enum_validator(PaymentMethodAgilisAdvertisingRestApiOffers)
]
