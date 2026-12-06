from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .interest import Interest, InterestDict


class Offer(SdkBaseModel):
    """An Offer: a time-limited deal shown to Agilis members near the business, in the mode of the API key that reads
    it."""

    offer_id: Optional[int] = UNSET
    """The offer's id."""

    title: Optional[str] = UNSET
    """As created."""

    category: Optional[str] = UNSET
    """As created."""

    description: Optional[str] = UNSET
    """As created."""

    terms_and_conditions: Optional[str] = UNSET
    """As created."""

    advertised_name: Optional[Any] = UNSET
    """The business name members see; ``null`` when your trading name is shown."""

    push_notification_title: Optional[str] = UNSET
    """The notification members who opted in get when the offer starts. ``null`` on offers created before these fields
    existed: those offers are never sent as a notification."""

    push_notification_message: Optional[str] = UNSET
    """The notification members who opted in get when the offer starts. ``null`` on offers created before these fields
    existed: those offers are never sent as a notification."""

    button_preset: Optional[str] = UNSET
    """The button's text: ``claim_offer``, ``visit_website``, ``install_app``, ``book_now``, ``get_directions`` or
    ``custom``. ``claim_offer`` on offers created before the button text could be chosen."""

    button_text: Optional[Any] = UNSET
    """Your own button text when ``button_preset`` is ``custom``; otherwise ``null``."""

    url: Optional[str] = UNSET
    """As created."""

    image: Optional[str] = UNSET
    """Signed URL of the image. It expires, so do not store it."""

    latitude: Optional[float] = UNSET
    """Where the offer is shown."""

    longitude: Optional[float] = UNSET
    """Where the offer is shown."""

    radius: Optional[int] = UNSET
    """Where the offer is shown."""

    gender: Optional[list[str]] = UNSET
    """For example ``["Male","Female"]``; empty when the offer targets every gender."""

    interests: Optional[list[Interest]] = UNSET
    """``{interest_id, interest_name}`` objects; empty when no interest targeting was applied."""

    start_datetime: Optional[str] = UNSET
    """ISO 8601, UTC."""

    expiry_datetime: Optional[str] = UNSET
    """ISO 8601, UTC."""

    creation_datetime: Optional[str] = UNSET
    """ISO 8601, UTC."""

    offer_status: Optional[str] = UNSET
    """Awaiting Payment, Active, Scheduled, Paused or Ended."""

    status: Optional[str] = UNSET
    """``enabled`` or ``disabled``: whether an Admin has disabled the offer."""


class OfferDict(TypedDict):
    offer_id: NotRequired[int]
    title: NotRequired[str]
    category: NotRequired[str]
    description: NotRequired[str]
    terms_and_conditions: NotRequired[str]
    advertised_name: NotRequired[Any]
    push_notification_title: NotRequired[str]
    push_notification_message: NotRequired[str]
    button_preset: NotRequired[str]
    button_text: NotRequired[Any]
    url: NotRequired[str]
    image: NotRequired[str]
    latitude: NotRequired[float]
    longitude: NotRequired[float]
    radius: NotRequired[int]
    gender: NotRequired[list[str]]
    interests: NotRequired[list[InterestDict]]
    start_datetime: NotRequired[str]
    expiry_datetime: NotRequired[str]
    creation_datetime: NotRequired[str]
    offer_status: NotRequired[str]
    status: NotRequired[str]
