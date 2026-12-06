from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeListWebhookEvents(str, Enum):
    OFFER_CREATED = "offer.created"
    OFFER_PAYMENT_SUCCEEDED = "offer.payment_succeeded"
    OFFER_PAYMENT_FAILED = "offer.payment_failed"
    OFFER_STARTED = "offer.started"
    OFFER_PAUSED = "offer.paused"
    OFFER_RESUMED = "offer.resumed"
    OFFER_ENDED = "offer.ended"
    OFFER_DELETED = "offer.deleted"
    OFFER_DISABLED = "offer.disabled"
    OFFER_ENABLED = "offer.enabled"
    EVENT_PUBLISHED = "event.published"
    EVENT_UPDATED = "event.updated"
    EVENT_RESCHEDULED = "event.rescheduled"
    EVENT_CANCELLED = "event.cancelled"
    EVENT_DELETED = "event.deleted"
    EVENT_ENDED = "event.ended"
    BALANCE_TOPPED_UP = "balance.topped_up"
    BALANCE_LOW = "balance.low"
    INVOICE_CREATED = "invoice.created"
    TERMS_VERSION_ISSUED = "terms.version_issued"

    __str__ = str.__str__


TypeListWebhookEventsOrStr: TypeAlias = Annotated[
    TypeListWebhookEvents | str, open_enum_validator(TypeListWebhookEvents)
]
