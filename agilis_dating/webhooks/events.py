from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ..core import Unknown, WebhookRequest, decode_json
from ..models.balance_low_request import BalanceLowRequest
from ..models.balance_topped_up_request import BalanceToppedUpRequest
from ..models.event_cancelled_request import EventCancelledRequest
from ..models.event_deleted_request import EventDeletedRequest
from ..models.event_ended_request import EventEndedRequest
from ..models.event_published_request import EventPublishedRequest
from ..models.event_rescheduled_request import EventRescheduledRequest
from ..models.event_updated_request import EventUpdatedRequest
from ..models.invoice_created_request import InvoiceCreatedRequest
from ..models.offer_created_request import OfferCreatedRequest
from ..models.offer_deleted_request import OfferDeletedRequest
from ..models.offer_disabled_request import OfferDisabledRequest
from ..models.offer_enabled_request import OfferEnabledRequest
from ..models.offer_ended_request import OfferEndedRequest
from ..models.offer_paused_request import OfferPausedRequest
from ..models.offer_payment_failed_request import OfferPaymentFailedRequest
from ..models.offer_payment_succeeded_request import OfferPaymentSucceededRequest
from ..models.offer_resumed_request import OfferResumedRequest
from ..models.offer_started_request import OfferStartedRequest
from ..models.terms_version_issued_request import TermsVersionIssuedRequest

AgilisDatingEventPayload: TypeAlias = Annotated[
    (
        OfferCreatedRequest
        | OfferPaymentSucceededRequest
        | OfferPaymentFailedRequest
        | OfferStartedRequest
        | OfferPausedRequest
        | OfferResumedRequest
        | OfferEndedRequest
        | OfferDeletedRequest
        | OfferDisabledRequest
        | OfferEnabledRequest
        | EventPublishedRequest
        | EventUpdatedRequest
        | EventRescheduledRequest
        | EventCancelledRequest
        | EventDeletedRequest
        | EventEndedRequest
        | BalanceToppedUpRequest
        | BalanceLowRequest
        | InvoiceCreatedRequest
        | TermsVersionIssuedRequest
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]


def parse_webhook_event(request: WebhookRequest) -> AgilisDatingEventPayload:
    return decode_json[AgilisDatingEventPayload](request.body)
