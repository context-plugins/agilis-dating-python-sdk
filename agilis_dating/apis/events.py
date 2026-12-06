from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncFileInput,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    FileInput,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    file_part,
    json_body,
    json_decoder,
    multipart_body,
    param,
    unwrap,
)
from ..errors.cancel_event_error import CancelEventErrorBody, cancel_event_error_mapper
from ..errors.delete_event_error import DeleteEventErrorBody, delete_event_error_mapper
from ..errors.edit_event_error import EditEventErrorBody, edit_event_error_mapper
from ..errors.get_event_analytics_error import GetEventAnalyticsErrorBody, get_event_analytics_error_mapper
from ..errors.get_event_config_error import GetEventConfigErrorBody, get_event_config_error_mapper
from ..errors.get_event_error import GetEventErrorBody, get_event_error_mapper
from ..errors.list_event_categories_error import ListEventCategoriesErrorBody, list_event_categories_error_mapper
from ..errors.list_event_currencies_error import ListEventCurrenciesErrorBody, list_event_currencies_error_mapper
from ..errors.list_events_error import ListEventsErrorBody, list_events_error_mapper
from ..errors.preview_event_error import PreviewEventErrorBody, preview_event_error_mapper
from ..errors.publish_event_error import PublishEventErrorBody, publish_event_error_mapper
from ..errors.reschedule_event_error import RescheduleEventErrorBody, reschedule_event_error_mapper
from ..models.enums.environment_list_events import EnvironmentListEventsOrStr
from ..models.enums.environment_model import EnvironmentModelOrStr
from ..models.enums.environment_publish_event import EnvironmentPublishEventOrStr
from ..models.enums.event_status import EventStatusOrStr
from ..models.enums.interval import IntervalOrStr
from ..models.enums.payment_method import PaymentMethodOrStr
from ..models.event import Event
from ..models.event_categories_response import EventCategoriesResponse
from ..models.event_config_response import EventConfigResponse
from ..models.event_currencies_response import EventCurrenciesResponse
from ..models.events_analytics_response import EventsAnalyticsResponse
from ..models.events_cancel_response import EventsCancelResponse
from ..models.events_preview_response import EventsPreviewResponse
from ..models.events_reschedule_request import EventsRescheduleRequest, EventsRescheduleRequestDict
from ..models.events_reschedule_response import EventsRescheduleResponse
from ..models.events_response import EventsResponse
from ..models.events_response_delete_event import EventsResponseDeleteEvent
from ..models.events_response_edit_event import EventsResponseEditEvent
from ..models.events_response_list_events import EventsResponseListEvents
from ..server.server import Server


class Events:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EventsWithRawResponse(client, server, auth)

    def cancel_event(
        self, event_id: int, *, dry_run: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> EventsCancelResponse:
        """Cancels a published event. **Irreversible, and the listing fee is not refunded.** Within a few minutes the
        app marks it cancelled and every open or accepted invitation to it is cancelled. **You are responsible for
        informing everyone who booked through your own booking system**; Agilis may notify its members but does not
        guarantee it. Please cancel rather than leaving a listing up for an event that is not running, so nobody turns
        up to a closed door. No request body.

        Args:
            event_id: Path parameter. Example: ``3104``
            dry_run: Optional. ``true`` checks that the event can be cancelled and answers ``dry_run: true``. Nothing
                changes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Event cancelled. The listing fee is not refunded. E2: The event has already ended or been cancelled.

        Raises:
            ApiError: Invalid or missing API key, or a disabled account. Every bad key gets the same 401. E1: The event
                was not found on this account (HTTP 404). Rate limit exceeded (60 requests a minute per API key, or
                repeated invalid keys): wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode |
                RawError``."""
        return unwrap(self._with_raw_response.cancel_event(event_id, dry_run=dry_run, request_options=request_options))

    def delete_event(
        self, event_id: int, *, dry_run: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> EventsResponseDeleteEvent:
        """Removes an event that no member has interacted with yet, for example one published by mistake. Once any
        member has marked themselves as going, invited someone, or opened your booking page, the event can no longer be
        deleted: cancel it instead, so those members are told. Deleting does not return the listing fee.

        Args:
            event_id: Path parameter. Example: ``3104``
            dry_run: Optional. ``true`` checks that the event can be deleted and answers ``dry_run: true`` (or ``E5`` if
                members have interacted). Nothing changes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Event deleted. E5: Members have already interacted with this event. Use ``POST
                /events/{event_id}/cancel``.

        Raises:
            ApiError: Invalid or missing API key, or a disabled account. Every bad key gets the same 401. E1: The event
                was not found on this account (HTTP 404). Rate limit exceeded (60 requests a minute per API key, or
                repeated invalid keys): wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode |
                RawError``."""
        return unwrap(self._with_raw_response.delete_event(event_id, dry_run=dry_run, request_options=request_options))

    def edit_event(
        self,
        event_id: int,
        *,
        title: str | None = None,
        description: str | None = None,
        url: str | None = None,
        advertised_name: str | None = None,
        venue_name: str | None = None,
        address: str | None = None,
        city: str | None = None,
        country_code: str | None = None,
        location: str | None = None,
        price_min: str | None = None,
        price_max: str | None = None,
        currency: str | None = None,
        image: FileInput | None = None,
        preview_token: str | None = None,
        source_event_id: str | None = None,
        crop_x: int | None = None,
        crop_y: int | None = None,
        crop_w: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EventsResponseEditEvent:
        """Changes a published event, **free of charge**. Send only the fields to change. Editable: title, description,
        booking page, ticket price, venue and image. **Not dates** — use Reschedule. A wording change re-determines the
        category, which the response returns; preview first if you want to see it. A new image goes through the same
        checks as on publish and is stored at new URLs (invitations already sent keep the picture they were sent with).
        Members see the change within a few minutes. When uploading a file, send the request as ``POST`` with the header
        ``X-HTTP-Method-Override: PATCH``, because file uploads need a POST body. **You remain responsible for telling
        everyone who booked through your own booking system** about any change; Agilis may notify its members but does
        not guarantee it.

        Args:
            event_id: Path parameter. Example: ``3104``
            title: Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send
                ``advertised_name`` empty to go back to your trading name. Changing only the name does not change the
                category and notifies nobody.
            description: Same rules as on publish. Changing the venue tells members who are going that the venue
                changed. Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not
                change the category and notifies nobody.
            url: Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send
                ``advertised_name`` empty to go back to your trading name. Changing only the name does not change the
                category and notifies nobody.
            advertised_name: Same rules as on publish. Changing the venue tells members who are going that the venue
                changed. Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not
                change the category and notifies nobody.
            venue_name: Same rules as on publish. Changing the venue tells members who are going that the venue changed.
                Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not change
                the category and notifies nobody.
            address: Same rules as on publish. Changing the venue tells members who are going that the venue changed.
                Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not change
                the category and notifies nobody.
            city: Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send
                ``advertised_name`` empty to go back to your trading name. Changing only the name does not change the
                category and notifies nobody.
            country_code: Same rules as on publish. Changing the venue tells members who are going that the venue
                changed. Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not
                change the category and notifies nobody.
            location: Same rules as on publish. Changing the venue tells members who are going that the venue changed.
                Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not change
                the category and notifies nobody.
            price_min: A price change must send all three (all blank to show no price).
            price_max: A price change must send all three (all blank to show no price).
            currency: A price change must send all three (all blank to show no price).
            image: A replacement picture. Same rules as on publish; moderated.
            preview_token: Alternatives to ``image``, as on publish.
            source_event_id: Alternatives to ``image``, as on publish.
            crop_x: On its own: re-frame the existing image from the stored original, with no re-upload. With ``image``:
                the area of the new picture.
            crop_y: On its own: re-frame the existing image from the stored original, with no re-upload. With ``image``:
                the area of the new picture.
            crop_w: On its own: re-frame the existing image from the stored original, with no re-upload. With ``image``:
                the area of the new picture.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Event updated. ``changed_fields`` lists what changed; ``category`` is the category after the change;
                ``venue_changed`` says whether members will be told of a venue change. E2: A new image failed content
                moderation (nothing changed), or the event has ended or been cancelled and cannot be edited.

        Raises:
            ApiError: E1: Invalid input; dates sent (use Reschedule); or nothing to change. Invalid or missing API key,
                or a disabled account. Every bad key gets the same 401. E1: The event was not found on this account
                (HTTP 404). Rate limit exceeded (60 requests a minute per API key, or repeated invalid keys): wait for
                the number of seconds in Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            self._with_raw_response.edit_event(
                event_id,
                title=title,
                description=description,
                url=url,
                advertised_name=advertised_name,
                venue_name=venue_name,
                address=address,
                city=city,
                country_code=country_code,
                location=location,
                price_min=price_min,
                price_max=price_max,
                currency=currency,
                image=image,
                preview_token=preview_token,
                source_event_id=source_event_id,
                crop_x=crop_x,
                crop_y=crop_y,
                crop_w=crop_w,
                request_options=request_options,
            ),
        )

    def get_event(self, event_id: int, *, request_options: RequestOptionsOrDict | None = None) -> Event:
        """One event: the same fields as the list, plus what it cost (``listing_price``, ``billing_currency``,
        ``invoice_id``), whether you may change it (``can_manage``, ``can_delete``), whether members have interacted
        with it, the stored image's size and crop (``image_master``), and its ``history``: every action taken on it, by
        whom and when.

        Args:
            event_id: Path parameter. Example: ``3104``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Event returned.

        Raises:
            ApiError: Invalid or missing API key, or a disabled account. Every bad key gets the same 401. E1: The event
                was not found on this account (HTTP 404). Rate limit exceeded (60 requests a minute per API key, or
                repeated invalid keys): wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode |
                RawError``."""
        return unwrap(self._with_raw_response.get_event(event_id, request_options=request_options))

    def get_event_analytics(
        self, event_id: int, interval: IntervalOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> EventsAnalyticsResponse:
        """Returns engagement for one event over the requested interval. Figures are refreshed every few minutes;
        ``as_of`` says when, and is ``null`` until the first member interaction.

        Args:
            event_id: Path parameter. Example: ``3104``
            interval: One of ``24h``, ``7d``, ``30d``, ``60d``, ``90d`` or ``all``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Analytics returned successfully.

        Raises:
            ApiError: Missing or invalid ``interval``. Missing or invalid API key, or disabled account. The event was
                not found on this account. Rate limit exceeded (60 requests a minute per API key, or repeated invalid
                keys): wait for the number of seconds in Retry-After. Internal server error. ``error`` is ``ReturnCode |
                RawError``."""
        return unwrap(self._with_raw_response.get_event_analytics(event_id, interval, request_options=request_options))

    def get_event_config(self, *, request_options: RequestOptionsOrDict | None = None) -> EventConfigResponse:
        """What publishing costs, your own balance (the API key owner's, which pays for what you publish) and the
        Organisation total, whether LIVE publishing is open, the accepted currencies and the image limits. Useful before
        a publish, or to show the fee in your own system. ``listing_fee`` is £10 converted at the day's European Central
        Bank reference rate into your organisation's billing currency (``currency``); ``exchange_rate_per_gbp`` is the
        rate used and ``exchange_rate_date`` its date (``1`` and ``null`` for GBP). All three are ``null`` when your
        billing currency cannot be billed right now (see ``E6`` on Publish Event). ``environment`` is your API key's
        mode (``TEST`` or ``LIVE``), and ``balance`` and ``organisation_balance`` are the balances for that mode: **TEST
        and LIVE balances are separate**, so a TEST key never shows the LIVE balance.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Returned successfully.

        Raises:
            ApiError: Missing or invalid API key, or disabled account. Rate limit exceeded (60 requests a minute per API
                key, or repeated invalid keys): wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode
                | RawError``."""
        return unwrap(self._with_raw_response.get_event_config(request_options=request_options))

    def list_event_categories(self, *, request_options: RequestOptionsOrDict | None = None) -> EventCategoriesResponse:
        """Returns the Agilis event categories, **for display**: for example to label an event in your own system with
        the category the API chose for it. It is not an input. The category of an event is determined from its title,
        description and venue name (see `Preview Event <https://www.agilis.dating/api-doc#previewEventSectionid>`__).
        Names are returned in the language of your ``Accept-Language`` header, falling back to English.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Categories returned successfully.

        Raises:
            ApiError: Missing or invalid API key, or disabled account. Rate limit exceeded (60 requests a minute per API
                key, or repeated invalid keys): wait for the number of seconds in Retry-After. Internal server error.
                ``error`` is ``ReturnCode | RawError``."""
        return unwrap(self._with_raw_response.list_event_categories(request_options=request_options))

    def list_event_currencies(self, *, request_options: RequestOptionsOrDict | None = None) -> EventCurrenciesResponse:
        """The currency codes a ticket price may be quoted in: every currency with an exchange rate on file, which is
        what lets the app sort events by price across currencies. Use one of these for ``currency`` on publish and edit.
        This is the currency members see on the price pill; it has no effect on what you are charged.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Currencies returned successfully.

        Raises:
            ApiError: Missing or invalid API key, or disabled account. Rate limit exceeded (60 requests a minute per API
                key, or repeated invalid keys): wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode
                | RawError``."""
        return unwrap(self._with_raw_response.list_event_currencies(request_options=request_options))

    def list_events(
        self,
        environment: EnvironmentListEventsOrStr,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        event_status: EventStatusOrStr | None = None,
        owner_user_id: int | None = None,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EventsResponseListEvents:
        """Returns events, newest first, with cursor pagination in the same envelope as ``GET /offers``. **Who sees
        what:** an organisation admin's key sees every event in the organisation, whoever created it; a developer's key
        sees the whole organisation's events read-only; an advertiser's key sees its own. ``attendees`` is always a
        **band** (``<10``, ``10-25``, ``26-50``, ``50+``), never an exact number: member privacy comes first, and an
        exact count on a small event would let attendance be inferred.

        Args:
            environment: ``test`` or ``live``. Case-insensitive. Must be your API key's own mode.
            limit: Between 1 and 100. Default ``20``.
            cursor: The ``next_cursor`` from the previous page.
            event_status: One of ``upcoming``, ``scheduled``, ``rescheduled``, ``cancelled`` or ``ended``.
            owner_user_id: Organisation admins: only the events created by this user.
            created_after: ISO 8601, UTC only.
            created_before: ISO 8601, UTC only.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Events returned successfully.

        Raises:
            ApiError: Missing or invalid ``environment``, ``limit``, ``cursor`` or filter. Missing or invalid API key,
                or disabled account. ``environment`` is not your API key's mode. Rate limit exceeded (60 requests a
                minute per API key, or repeated invalid keys): wait for the number of seconds in Retry-After. Internal
                server error. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            self._with_raw_response.list_events(
                environment,
                limit=limit,
                cursor=cursor,
                event_status=event_status,
                owner_user_id=owner_user_id,
                created_after=created_after,
                created_before=created_before,
                request_options=request_options,
            ),
        )

    def preview_event(
        self,
        title: str,
        description: str,
        venue_name: str,
        address: str,
        city: str,
        country_code: str,
        location: list[float],
        starts_at: RFC3339DateTime,
        ends_at: RFC3339DateTime,
        url: str,
        environment: EnvironmentModelOrStr,
        *,
        advertised_name: str | None = None,
        price_min: float | None = None,
        price_max: float | None = None,
        currency: str | None = None,
        image: FileInput | None = None,
        crop_x: int | None = None,
        crop_y: int | None = None,
        crop_w: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EventsPreviewResponse:
        """Shows you what ``POST /events`` would do, **without publishing or charging**: the category your wording will
        get, the fee and your balance, and — if you include an image — the processed picture with its 16:9 crop applied,
        plus a ``preview_token`` that ``POST /events`` accepts instead of the file, so the published image is
        byte-for-byte the one you saw. Same fields as ``POST /events``; ``image`` and ``payment_method`` are optional
        and no ``Idempotency-Key`` is needed. A rejected image returns ``E2`` here, before any payment. **Rate-limited**
        per organisation (60 previews per hour): each preview costs an image check and a classification.

        Args:
            title: Up to 120 characters.
            description: Up to 5,000 characters.
            venue_name: Example: ``Bar Salsa``. Read, with the title and description, to determine the category.
            address: Street address of the venue.
            city: Example: ``London``
            country_code: ISO 3166-1 alpha-2. Example: ``GB`` (not UK).
            location: Latitude first, then longitude, of the venue. Example: ``51.5133``, ``-0.1300``. **Coordinates are
                required and an address is not a substitute.** Every member sees how far the venue is from them, and
                that distance orders the list and drives the radius filter. ``address`` and ``city`` are shown to
                members but are never converted to coordinates on our side.
            starts_at: ISO 8601, UTC only. Must be in the future and no more than 5 years ahead. Example:
                ``2027-10-16T18:30:00Z``
            ends_at: ISO 8601, UTC only. Must be after ``starts_at``.
            url: **Required.** The http(s) address of your own booking page. Members tap through to it to book; Agilis
                does not sell tickets. An event cannot be published without one.
            environment: ``TEST`` or ``LIVE``. Must be your API key's own mode (HTTP 403 otherwise). Decides whether
                ``balance_after`` subtracts the fee; ``balance`` is the balance for that mode.
            advertised_name: The business name members see as “Listed by …” instead of your trading name. Up to 100
                characters; must not start with http://, https:// or www.; no HTML or line breaks. Omit or send empty to
                show your trading name. You must be authorised by the business you name.
            price_min: Ticket price, shown to members. Omit both to show no price (such events sort after priced ones
                when members sort by price). Send ``0`` for both to mark the event as free. Send the same value twice
                for a single price.
            price_max: Ticket price, shown to members. Omit both to show no price (such events sort after priced ones
                when members sort by price). Send ``0`` for both to mark the event as free. Send the same value twice
                for a single price.
            currency: Currency of the ticket price, one of https://www.agilis.dating/api-doc#eventCurrenciesSectionid.
                Required whenever a price is supplied. It describes the ticket price only and has no effect on what you
                are charged.
            image: JPG or PNG, detected from the file's content (not its name), up to **10 MB**, at least **1280 × 720**
                pixels. Members see events at 16:9: the image is scaled to fill a 16:9 frame with its centre kept and
                the overflow trimmed (a *centred cover crop*), never stretched or letterboxed. Pass ``crop[x]``,
                ``crop[y]``, ``crop[w]`` to choose the area yourself. If the area would be below 1280 × 720 the image is
                rejected rather than enlarged. Every image is decoded and re-encoded (so only a fresh copy is stored,
                with EXIF data including GPS removed), content-moderated, and scanned. Use ``POST /events/preview`` to
                see the result before paying.
            crop_x: With ``image``: the top-left corner and width, in pixels of the uploaded image, of the 16:9 area to
                use. The height is derived. Minimum width 1280. Omit for the centred cover crop.
            crop_y: With ``image``: the top-left corner and width, in pixels of the uploaded image, of the 16:9 area to
                use. The height is derived. Minimum width 1280. Omit for the centred cover crop.
            crop_w: With ``image``: the top-left corner and width, in pixels of the uploaded image, of the 16:9 area to
                use. The height is derived. Minimum width 1280. Omit for the centred cover crop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Preview returned. ``category`` is what publishing this wording will get; ``image.preview_token`` is
                single-use, bound to your organisation and valid for 24 hours (``expires_at``); ``image.preview_url`` is
                a short-lived signed link to the processed picture. ``listing_fee`` is in your billing currency
                (``currency``). If your billing currency cannot be billed right now, the preview still returns ``S1``,
                with ``listing_fee`` ``null`` and ``balance_sufficient`` ``false``, and publishing would return ``E6``.
                E2: The image failed content moderation.

        Raises:
            ApiError: E1: Missing or invalid input, including an image that is too large, too small or not a JPEG/PNG.
                The ``message`` says which. Invalid or missing API key, or a disabled account. Every bad key gets the
                same 401. E8: Too many previews this hour. Wait and retry. Rate limit exceeded (60 requests a minute per
                API key, or repeated invalid keys): wait for the number of seconds in Retry-After. ``error`` is
                ``ReturnCode | RawError``."""
        return unwrap(
            self._with_raw_response.preview_event(
                title,
                description,
                venue_name,
                address,
                city,
                country_code,
                location,
                starts_at,
                ends_at,
                url,
                environment,
                advertised_name=advertised_name,
                price_min=price_min,
                price_max=price_max,
                currency=currency,
                image=image,
                crop_x=crop_x,
                crop_y=crop_y,
                crop_w=crop_w,
                request_options=request_options,
            ),
        )

    def publish_event(
        self,
        idempotency_key: str,
        title: str,
        description: str,
        venue_name: str,
        address: str,
        city: str,
        country_code: str,
        location: list[float],
        starts_at: RFC3339DateTime,
        ends_at: RFC3339DateTime,
        url: str,
        payment_method: PaymentMethodOrStr,
        environment: EnvironmentPublishEventOrStr,
        *,
        dry_run: bool | None = None,
        advertised_name: str | None = None,
        price_min: float | None = None,
        price_max: float | None = None,
        currency: str | None = None,
        image: FileInput | None = None,
        preview_token: str | None = None,
        source_event_id: int | None = None,
        crop_x: int | None = None,
        crop_y: int | None = None,
        crop_w: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EventsResponse:
        """Publishes one dated event. Sent as ``multipart/form-data``. Publishing costs one flat price, deducted from
        your balance: **£10, converted into your organisation's billing currency at the day's European Central Bank
        reference rate**. The charge and the event are created together: if your balance is too low, nothing is created
        and nothing is charged. Listings are **non-refundable** once published, including if you later cancel. A
        recurring class is one event per date. **There is no ``category_id``:** the category is determined from your
        title, description and venue name and returned in the response — preview it first if you want to see it before
        paying.

        Args:
            idempotency_key: A unique value per event, for example a UUID. Retrying with the same key and the same
                fields returns the original response and never charges twice.
            title: Up to 120 characters.
            description: Up to 5,000 characters.
            venue_name: Example: ``Bar Salsa``. Read, with the title and description, to determine the category.
            address: Street address of the venue.
            city: Example: ``London``
            country_code: ISO 3166-1 alpha-2. Example: ``GB`` (not UK).
            location: Latitude first, then longitude, of the venue. Example: ``51.5133``, ``-0.1300``. **Coordinates are
                required and an address is not a substitute.** Every member sees how far the venue is from them, and
                that distance orders the list and drives the radius filter. ``address`` and ``city`` are shown to
                members but are never converted to coordinates on our side.
            starts_at: ISO 8601, UTC only. Must be in the future and no more than 5 years ahead. Example:
                ``2027-10-16T18:30:00Z``
            ends_at: ISO 8601, UTC only. Must be after ``starts_at``.
            url: **Required.** The http(s) address of your own booking page. Members tap through to it to book; Agilis
                does not sell tickets. An event cannot be published without one.
            payment_method: ``B`` — pay from your balance. Payment by Stripe link is not available for events.
            environment: ``TEST`` or ``LIVE``. Must be your API key's own mode: a ``pk_live_`` key publishes LIVE events
                only, a ``pk_test_`` key TEST events only (HTTP 403 otherwise). A TEST event is validated, classified
                and moderated in full, including the balance check against your TEST balance, but is never charged,
                never invoiced and never shown to members.
            dry_run: Optional. ``true`` runs every check a real publish makes (the fields, LIVE availability, the Terms,
                the fee, the category, the image and its moderation, your balance and any spending limit) and gives the
                same answer, or the same refusal, that the publish would. On success it gives ``listing_fee``,
                ``amount_to_charge``, ``category``, and ``balance`` and ``balance_after`` (your own balance before and
                after), marked ``dry_run: true``. Nothing is created, stored or charged, and no ``Idempotency-Key`` is
                needed.
            advertised_name: The business name members see as “Listed by …” instead of your trading name. Up to 100
                characters; must not start with http://, https:// or www.; no HTML or line breaks. Omit or send empty to
                show your trading name. You must be authorised by the business you name.
            price_min: Ticket price, shown to members. Omit both to show no price (such events sort after priced ones
                when members sort by price). Send ``0`` for both to mark the event as free. Send the same value twice
                for a single price.
            price_max: Ticket price, shown to members. Omit both to show no price (such events sort after priced ones
                when members sort by price). Send ``0`` for both to mark the event as free. Send the same value twice
                for a single price.
            currency: Currency of the ticket price, one of https://www.agilis.dating/api-doc#eventCurrenciesSectionid.
                Required whenever a price is supplied. It describes the ticket price only and has no effect on what you
                are charged.
            image: JPG or PNG, detected from the file's content (not its name), up to **10 MB**, at least **1280 × 720**
                pixels. Members see events at 16:9: the image is scaled to fill a 16:9 frame with its centre kept and
                the overflow trimmed (a *centred cover crop*), never stretched or letterboxed. Pass ``crop[x]``,
                ``crop[y]``, ``crop[w]`` to choose the area yourself. If the area would be below 1280 × 720 the image is
                rejected rather than enlarged. Every image is decoded and re-encoded (so only a fresh copy is stored,
                with EXIF data including GPS removed), content-moderated, and scanned. Use ``POST /events/preview`` to
                see the result before paying.
            preview_token: From ``POST /events/preview``. Publishes exactly the image you previewed, with the crop you
                saw. Single-use.
            source_event_id: Reuse the image of one of your organisation's existing events, for example last week's
                class. The image is copied to the new event (not shared). Send ``crop[]`` on a later ``PATCH`` to
                re-frame it.
            crop_x: With ``image`` only: the 16:9 area to use. See Preview Event.
            crop_y: With ``image`` only: the 16:9 area to use. See Preview Event.
            crop_w: With ``image`` only: the 16:9 area to use. See Preview Event.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Event published. ``amount_charged`` and ``currency`` show what was taken from your balance, in your
                billing currency (0 for TEST); ``category`` is the category determined for it. A LIVE event appears in
                the app within a few minutes. E2: The image failed content moderation. Nothing was charged. Retry with
                the same Idempotency-Key and a different image. E3: Insufficient balance. Nothing was created. LIVE: top
                up in the Ad Portal. TEST: add free test funds with `POST /balance/test-funds
                <https://www.agilis.dating/api-doc#testFundsSection>`__ (MCP: ``add_test_funds``; no card, nothing
                charged). Then retry with the same Idempotency-Key. The TEST message says so: "Your Test balance is
                insufficient. Add free test funds with POST /balance/test-funds (MCP: add_test_funds) or in the Ad
                Portal under Balance, then try again." (see `Add Test Funds
                <https://www.agilis.dating/api-doc#testFundsSection>`__). E17: LIVE only: this would go over one of your
                organisation's spending limits (for one listing, a day or a month, the organisation's or the API key
                owner's own). Nothing was created or charged. ``limit`` gives ``applies_to`` (``organisation`` or
                ``person``), ``period`` (``listing``, ``day`` or ``month``), ``amount``, ``spent``, ``price``,
                ``currency``, ``resets_at`` (UTC, ``null`` for one listing) and ``time_zone``. An Org Admin sets limits
                in the Ad Portal under Settings. A dry run returns the same.

        Raises:
            ApiError: E1: Missing or invalid input: no ``url``; no image source, or more than one; a ``starts_at`` in
                the past, ``ends_at`` before ``starts_at``, or more than 5 years ahead; bad ``country_code``; a price
                without a ``currency``, or a currency not in ``GET /event-currencies``; an image that is too large, too
                small, not a JPEG/PNG, or whose crop area is below 1280 × 720; an invalid, used or expired
                ``preview_token``; a ``source_event_id`` that is not yours; an ``advertised_name`` over 100 characters,
                starting with http://, https:// or www., or containing HTML or a line break. The ``message`` says which.
                E6: Your organisation's billing currency cannot be billed right now. Nothing was created or charged. The
                message is either ``Your organisation's currency (XYZ) is not one Agilis bills in. An Org Admin can
                choose a supported billing currency in the Ad Portal. You have not been charged. The event has not been
                created.`` or ``Prices in XYZ are temporarily unavailable because the exchange rate is out of date.
                Please try again later. You have not been charged. The event has not been created.``, with your currency
                code in place of XYZ. Invalid or missing API key, or a disabled account. Every bad key gets the same
                401. E7: LIVE publishing is temporarily unavailable. Nothing was created or charged. Retry later with
                the same Idempotency-Key. E9: Your organisation has not accepted the current Agilis Advertising Terms
                and Conditions. Nothing was created or charged. An Org Admin must accept them in the Ad Portal
                (`adportal.agilis.dating <https://adportal.agilis.dating>`__); then retry with the same Idempotency-Key.
                Editing, rescheduling, cancelling and deleting existing events are not affected. E1: ``environment`` is
                not your API key's mode. Nothing was created or charged. A request with this Idempotency-Key is still
                being processed. This Idempotency-Key was already used with different fields. Rate limit exceeded (60
                requests a minute per API key, or repeated invalid keys): wait for the number of seconds in Retry-After.
                ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            self._with_raw_response.publish_event(
                idempotency_key,
                title,
                description,
                venue_name,
                address,
                city,
                country_code,
                location,
                starts_at,
                ends_at,
                url,
                payment_method,
                environment,
                dry_run=dry_run,
                advertised_name=advertised_name,
                price_min=price_min,
                price_max=price_max,
                currency=currency,
                image=image,
                preview_token=preview_token,
                source_event_id=source_event_id,
                crop_x=crop_x,
                crop_y=crop_y,
                crop_w=crop_w,
                request_options=request_options,
            ),
        )

    def reschedule_event(
        self,
        event_id: int,
        body: EventsRescheduleRequest | EventsRescheduleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EventsRescheduleResponse:
        """Moves a published event to a new date, at no charge. Within a few minutes the app shows the new date, and
        anyone who had accepted an invitation to the event is asked to confirm again, because nobody has agreed to the
        new date yet. **You are responsible for informing everyone who booked through your own booking system** of the
        change and the reason for it; Agilis may notify its members but does not guarantee it, and is not responsible
        for communication about your event. Use this rather than cancelling and publishing again.

        Args:
            event_id: Path parameter. Example: ``3104``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Event rescheduled. E2: The event has already ended or been cancelled and cannot be amended.

        Raises:
            ApiError: E1: Invalid or unchanged dates. Invalid or missing API key, or a disabled account. Every bad key
                gets the same 401. E1: The event was not found on this account (HTTP 404). Rate limit exceeded (60
                requests a minute per API key, or repeated invalid keys): wait for the number of seconds in Retry-After.
                ``error`` is ``ReturnCode | RawError``."""
        return unwrap(self._with_raw_response.reschedule_event(event_id, body, request_options=request_options))

    @property
    def with_raw_response(self) -> EventsWithRawResponse:
        return self._with_raw_response


class AsyncEvents:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEventsWithRawResponse(client, server, auth)

    async def cancel_event(
        self, event_id: int, *, dry_run: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EventsCancelResponse:
        """Cancels a published event. **Irreversible, and the listing fee is not refunded.** Within a few minutes the
        app marks it cancelled and every open or accepted invitation to it is cancelled. **You are responsible for
        informing everyone who booked through your own booking system**; Agilis may notify its members but does not
        guarantee it. Please cancel rather than leaving a listing up for an event that is not running, so nobody turns
        up to a closed door. No request body.

        Args:
            event_id: Path parameter. Example: ``3104``
            dry_run: Optional. ``true`` checks that the event can be cancelled and answers ``dry_run: true``. Nothing
                changes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Event cancelled. The listing fee is not refunded. E2: The event has already ended or been cancelled.

        Raises:
            ApiError: Invalid or missing API key, or a disabled account. Every bad key gets the same 401. E1: The event
                was not found on this account (HTTP 404). Rate limit exceeded (60 requests a minute per API key, or
                repeated invalid keys): wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode |
                RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_event(event_id, dry_run=dry_run, request_options=request_options)
        )

    async def delete_event(
        self, event_id: int, *, dry_run: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EventsResponseDeleteEvent:
        """Removes an event that no member has interacted with yet, for example one published by mistake. Once any
        member has marked themselves as going, invited someone, or opened your booking page, the event can no longer be
        deleted: cancel it instead, so those members are told. Deleting does not return the listing fee.

        Args:
            event_id: Path parameter. Example: ``3104``
            dry_run: Optional. ``true`` checks that the event can be deleted and answers ``dry_run: true`` (or ``E5`` if
                members have interacted). Nothing changes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Event deleted. E5: Members have already interacted with this event. Use ``POST
                /events/{event_id}/cancel``.

        Raises:
            ApiError: Invalid or missing API key, or a disabled account. Every bad key gets the same 401. E1: The event
                was not found on this account (HTTP 404). Rate limit exceeded (60 requests a minute per API key, or
                repeated invalid keys): wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_event(event_id, dry_run=dry_run, request_options=request_options)
        )

    async def edit_event(
        self,
        event_id: int,
        *,
        title: str | None = None,
        description: str | None = None,
        url: str | None = None,
        advertised_name: str | None = None,
        venue_name: str | None = None,
        address: str | None = None,
        city: str | None = None,
        country_code: str | None = None,
        location: str | None = None,
        price_min: str | None = None,
        price_max: str | None = None,
        currency: str | None = None,
        image: AsyncFileInput | None = None,
        preview_token: str | None = None,
        source_event_id: str | None = None,
        crop_x: int | None = None,
        crop_y: int | None = None,
        crop_w: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EventsResponseEditEvent:
        """Changes a published event, **free of charge**. Send only the fields to change. Editable: title, description,
        booking page, ticket price, venue and image. **Not dates** — use Reschedule. A wording change re-determines the
        category, which the response returns; preview first if you want to see it. A new image goes through the same
        checks as on publish and is stored at new URLs (invitations already sent keep the picture they were sent with).
        Members see the change within a few minutes. When uploading a file, send the request as ``POST`` with the header
        ``X-HTTP-Method-Override: PATCH``, because file uploads need a POST body. **You remain responsible for telling
        everyone who booked through your own booking system** about any change; Agilis may notify its members but does
        not guarantee it.

        Args:
            event_id: Path parameter. Example: ``3104``
            title: Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send
                ``advertised_name`` empty to go back to your trading name. Changing only the name does not change the
                category and notifies nobody.
            description: Same rules as on publish. Changing the venue tells members who are going that the venue
                changed. Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not
                change the category and notifies nobody.
            url: Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send
                ``advertised_name`` empty to go back to your trading name. Changing only the name does not change the
                category and notifies nobody.
            advertised_name: Same rules as on publish. Changing the venue tells members who are going that the venue
                changed. Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not
                change the category and notifies nobody.
            venue_name: Same rules as on publish. Changing the venue tells members who are going that the venue changed.
                Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not change
                the category and notifies nobody.
            address: Same rules as on publish. Changing the venue tells members who are going that the venue changed.
                Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not change
                the category and notifies nobody.
            city: Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send
                ``advertised_name`` empty to go back to your trading name. Changing only the name does not change the
                category and notifies nobody.
            country_code: Same rules as on publish. Changing the venue tells members who are going that the venue
                changed. Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not
                change the category and notifies nobody.
            location: Same rules as on publish. Changing the venue tells members who are going that the venue changed.
                Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not change
                the category and notifies nobody.
            price_min: A price change must send all three (all blank to show no price).
            price_max: A price change must send all three (all blank to show no price).
            currency: A price change must send all three (all blank to show no price).
            image: A replacement picture. Same rules as on publish; moderated.
            preview_token: Alternatives to ``image``, as on publish.
            source_event_id: Alternatives to ``image``, as on publish.
            crop_x: On its own: re-frame the existing image from the stored original, with no re-upload. With ``image``:
                the area of the new picture.
            crop_y: On its own: re-frame the existing image from the stored original, with no re-upload. With ``image``:
                the area of the new picture.
            crop_w: On its own: re-frame the existing image from the stored original, with no re-upload. With ``image``:
                the area of the new picture.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Event updated. ``changed_fields`` lists what changed; ``category`` is the category after the change;
                ``venue_changed`` says whether members will be told of a venue change. E2: A new image failed content
                moderation (nothing changed), or the event has ended or been cancelled and cannot be edited.

        Raises:
            ApiError: E1: Invalid input; dates sent (use Reschedule); or nothing to change. Invalid or missing API key,
                or a disabled account. Every bad key gets the same 401. E1: The event was not found on this account
                (HTTP 404). Rate limit exceeded (60 requests a minute per API key, or repeated invalid keys): wait for
                the number of seconds in Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            await self._with_raw_response.edit_event(
                event_id,
                title=title,
                description=description,
                url=url,
                advertised_name=advertised_name,
                venue_name=venue_name,
                address=address,
                city=city,
                country_code=country_code,
                location=location,
                price_min=price_min,
                price_max=price_max,
                currency=currency,
                image=image,
                preview_token=preview_token,
                source_event_id=source_event_id,
                crop_x=crop_x,
                crop_y=crop_y,
                crop_w=crop_w,
                request_options=request_options,
            ),
        )

    async def get_event(self, event_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Event:
        """One event: the same fields as the list, plus what it cost (``listing_price``, ``billing_currency``,
        ``invoice_id``), whether you may change it (``can_manage``, ``can_delete``), whether members have interacted
        with it, the stored image's size and crop (``image_master``), and its ``history``: every action taken on it, by
        whom and when.

        Args:
            event_id: Path parameter. Example: ``3104``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Event returned.

        Raises:
            ApiError: Invalid or missing API key, or a disabled account. Every bad key gets the same 401. E1: The event
                was not found on this account (HTTP 404). Rate limit exceeded (60 requests a minute per API key, or
                repeated invalid keys): wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode |
                RawError``."""
        return unwrap(await self._with_raw_response.get_event(event_id, request_options=request_options))

    async def get_event_analytics(
        self, event_id: int, interval: IntervalOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EventsAnalyticsResponse:
        """Returns engagement for one event over the requested interval. Figures are refreshed every few minutes;
        ``as_of`` says when, and is ``null`` until the first member interaction.

        Args:
            event_id: Path parameter. Example: ``3104``
            interval: One of ``24h``, ``7d``, ``30d``, ``60d``, ``90d`` or ``all``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Analytics returned successfully.

        Raises:
            ApiError: Missing or invalid ``interval``. Missing or invalid API key, or disabled account. The event was
                not found on this account. Rate limit exceeded (60 requests a minute per API key, or repeated invalid
                keys): wait for the number of seconds in Retry-After. Internal server error. ``error`` is ``ReturnCode |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_event_analytics(event_id, interval, request_options=request_options)
        )

    async def get_event_config(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EventConfigResponse:
        """What publishing costs, your own balance (the API key owner's, which pays for what you publish) and the
        Organisation total, whether LIVE publishing is open, the accepted currencies and the image limits. Useful before
        a publish, or to show the fee in your own system. ``listing_fee`` is £10 converted at the day's European Central
        Bank reference rate into your organisation's billing currency (``currency``); ``exchange_rate_per_gbp`` is the
        rate used and ``exchange_rate_date`` its date (``1`` and ``null`` for GBP). All three are ``null`` when your
        billing currency cannot be billed right now (see ``E6`` on Publish Event). ``environment`` is your API key's
        mode (``TEST`` or ``LIVE``), and ``balance`` and ``organisation_balance`` are the balances for that mode: **TEST
        and LIVE balances are separate**, so a TEST key never shows the LIVE balance.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Returned successfully.

        Raises:
            ApiError: Missing or invalid API key, or disabled account. Rate limit exceeded (60 requests a minute per API
                key, or repeated invalid keys): wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode
                | RawError``."""
        return unwrap(await self._with_raw_response.get_event_config(request_options=request_options))

    async def list_event_categories(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EventCategoriesResponse:
        """Returns the Agilis event categories, **for display**: for example to label an event in your own system with
        the category the API chose for it. It is not an input. The category of an event is determined from its title,
        description and venue name (see `Preview Event <https://www.agilis.dating/api-doc#previewEventSectionid>`__).
        Names are returned in the language of your ``Accept-Language`` header, falling back to English.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Categories returned successfully.

        Raises:
            ApiError: Missing or invalid API key, or disabled account. Rate limit exceeded (60 requests a minute per API
                key, or repeated invalid keys): wait for the number of seconds in Retry-After. Internal server error.
                ``error`` is ``ReturnCode | RawError``."""
        return unwrap(await self._with_raw_response.list_event_categories(request_options=request_options))

    async def list_event_currencies(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EventCurrenciesResponse:
        """The currency codes a ticket price may be quoted in: every currency with an exchange rate on file, which is
        what lets the app sort events by price across currencies. Use one of these for ``currency`` on publish and edit.
        This is the currency members see on the price pill; it has no effect on what you are charged.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Currencies returned successfully.

        Raises:
            ApiError: Missing or invalid API key, or disabled account. Rate limit exceeded (60 requests a minute per API
                key, or repeated invalid keys): wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode
                | RawError``."""
        return unwrap(await self._with_raw_response.list_event_currencies(request_options=request_options))

    async def list_events(
        self,
        environment: EnvironmentListEventsOrStr,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        event_status: EventStatusOrStr | None = None,
        owner_user_id: int | None = None,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EventsResponseListEvents:
        """Returns events, newest first, with cursor pagination in the same envelope as ``GET /offers``. **Who sees
        what:** an organisation admin's key sees every event in the organisation, whoever created it; a developer's key
        sees the whole organisation's events read-only; an advertiser's key sees its own. ``attendees`` is always a
        **band** (``<10``, ``10-25``, ``26-50``, ``50+``), never an exact number: member privacy comes first, and an
        exact count on a small event would let attendance be inferred.

        Args:
            environment: ``test`` or ``live``. Case-insensitive. Must be your API key's own mode.
            limit: Between 1 and 100. Default ``20``.
            cursor: The ``next_cursor`` from the previous page.
            event_status: One of ``upcoming``, ``scheduled``, ``rescheduled``, ``cancelled`` or ``ended``.
            owner_user_id: Organisation admins: only the events created by this user.
            created_after: ISO 8601, UTC only.
            created_before: ISO 8601, UTC only.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Events returned successfully.

        Raises:
            ApiError: Missing or invalid ``environment``, ``limit``, ``cursor`` or filter. Missing or invalid API key,
                or disabled account. ``environment`` is not your API key's mode. Rate limit exceeded (60 requests a
                minute per API key, or repeated invalid keys): wait for the number of seconds in Retry-After. Internal
                server error. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            await self._with_raw_response.list_events(
                environment,
                limit=limit,
                cursor=cursor,
                event_status=event_status,
                owner_user_id=owner_user_id,
                created_after=created_after,
                created_before=created_before,
                request_options=request_options,
            ),
        )

    async def preview_event(
        self,
        title: str,
        description: str,
        venue_name: str,
        address: str,
        city: str,
        country_code: str,
        location: list[float],
        starts_at: RFC3339DateTime,
        ends_at: RFC3339DateTime,
        url: str,
        environment: EnvironmentModelOrStr,
        *,
        advertised_name: str | None = None,
        price_min: float | None = None,
        price_max: float | None = None,
        currency: str | None = None,
        image: AsyncFileInput | None = None,
        crop_x: int | None = None,
        crop_y: int | None = None,
        crop_w: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EventsPreviewResponse:
        """Shows you what ``POST /events`` would do, **without publishing or charging**: the category your wording will
        get, the fee and your balance, and — if you include an image — the processed picture with its 16:9 crop applied,
        plus a ``preview_token`` that ``POST /events`` accepts instead of the file, so the published image is
        byte-for-byte the one you saw. Same fields as ``POST /events``; ``image`` and ``payment_method`` are optional
        and no ``Idempotency-Key`` is needed. A rejected image returns ``E2`` here, before any payment. **Rate-limited**
        per organisation (60 previews per hour): each preview costs an image check and a classification.

        Args:
            title: Up to 120 characters.
            description: Up to 5,000 characters.
            venue_name: Example: ``Bar Salsa``. Read, with the title and description, to determine the category.
            address: Street address of the venue.
            city: Example: ``London``
            country_code: ISO 3166-1 alpha-2. Example: ``GB`` (not UK).
            location: Latitude first, then longitude, of the venue. Example: ``51.5133``, ``-0.1300``. **Coordinates are
                required and an address is not a substitute.** Every member sees how far the venue is from them, and
                that distance orders the list and drives the radius filter. ``address`` and ``city`` are shown to
                members but are never converted to coordinates on our side.
            starts_at: ISO 8601, UTC only. Must be in the future and no more than 5 years ahead. Example:
                ``2027-10-16T18:30:00Z``
            ends_at: ISO 8601, UTC only. Must be after ``starts_at``.
            url: **Required.** The http(s) address of your own booking page. Members tap through to it to book; Agilis
                does not sell tickets. An event cannot be published without one.
            environment: ``TEST`` or ``LIVE``. Must be your API key's own mode (HTTP 403 otherwise). Decides whether
                ``balance_after`` subtracts the fee; ``balance`` is the balance for that mode.
            advertised_name: The business name members see as “Listed by …” instead of your trading name. Up to 100
                characters; must not start with http://, https:// or www.; no HTML or line breaks. Omit or send empty to
                show your trading name. You must be authorised by the business you name.
            price_min: Ticket price, shown to members. Omit both to show no price (such events sort after priced ones
                when members sort by price). Send ``0`` for both to mark the event as free. Send the same value twice
                for a single price.
            price_max: Ticket price, shown to members. Omit both to show no price (such events sort after priced ones
                when members sort by price). Send ``0`` for both to mark the event as free. Send the same value twice
                for a single price.
            currency: Currency of the ticket price, one of https://www.agilis.dating/api-doc#eventCurrenciesSectionid.
                Required whenever a price is supplied. It describes the ticket price only and has no effect on what you
                are charged.
            image: JPG or PNG, detected from the file's content (not its name), up to **10 MB**, at least **1280 × 720**
                pixels. Members see events at 16:9: the image is scaled to fill a 16:9 frame with its centre kept and
                the overflow trimmed (a *centred cover crop*), never stretched or letterboxed. Pass ``crop[x]``,
                ``crop[y]``, ``crop[w]`` to choose the area yourself. If the area would be below 1280 × 720 the image is
                rejected rather than enlarged. Every image is decoded and re-encoded (so only a fresh copy is stored,
                with EXIF data including GPS removed), content-moderated, and scanned. Use ``POST /events/preview`` to
                see the result before paying.
            crop_x: With ``image``: the top-left corner and width, in pixels of the uploaded image, of the 16:9 area to
                use. The height is derived. Minimum width 1280. Omit for the centred cover crop.
            crop_y: With ``image``: the top-left corner and width, in pixels of the uploaded image, of the 16:9 area to
                use. The height is derived. Minimum width 1280. Omit for the centred cover crop.
            crop_w: With ``image``: the top-left corner and width, in pixels of the uploaded image, of the 16:9 area to
                use. The height is derived. Minimum width 1280. Omit for the centred cover crop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Preview returned. ``category`` is what publishing this wording will get; ``image.preview_token`` is
                single-use, bound to your organisation and valid for 24 hours (``expires_at``); ``image.preview_url`` is
                a short-lived signed link to the processed picture. ``listing_fee`` is in your billing currency
                (``currency``). If your billing currency cannot be billed right now, the preview still returns ``S1``,
                with ``listing_fee`` ``null`` and ``balance_sufficient`` ``false``, and publishing would return ``E6``.
                E2: The image failed content moderation.

        Raises:
            ApiError: E1: Missing or invalid input, including an image that is too large, too small or not a JPEG/PNG.
                The ``message`` says which. Invalid or missing API key, or a disabled account. Every bad key gets the
                same 401. E8: Too many previews this hour. Wait and retry. Rate limit exceeded (60 requests a minute per
                API key, or repeated invalid keys): wait for the number of seconds in Retry-After. ``error`` is
                ``ReturnCode | RawError``."""
        return unwrap(
            await self._with_raw_response.preview_event(
                title,
                description,
                venue_name,
                address,
                city,
                country_code,
                location,
                starts_at,
                ends_at,
                url,
                environment,
                advertised_name=advertised_name,
                price_min=price_min,
                price_max=price_max,
                currency=currency,
                image=image,
                crop_x=crop_x,
                crop_y=crop_y,
                crop_w=crop_w,
                request_options=request_options,
            ),
        )

    async def publish_event(
        self,
        idempotency_key: str,
        title: str,
        description: str,
        venue_name: str,
        address: str,
        city: str,
        country_code: str,
        location: list[float],
        starts_at: RFC3339DateTime,
        ends_at: RFC3339DateTime,
        url: str,
        payment_method: PaymentMethodOrStr,
        environment: EnvironmentPublishEventOrStr,
        *,
        dry_run: bool | None = None,
        advertised_name: str | None = None,
        price_min: float | None = None,
        price_max: float | None = None,
        currency: str | None = None,
        image: AsyncFileInput | None = None,
        preview_token: str | None = None,
        source_event_id: int | None = None,
        crop_x: int | None = None,
        crop_y: int | None = None,
        crop_w: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EventsResponse:
        """Publishes one dated event. Sent as ``multipart/form-data``. Publishing costs one flat price, deducted from
        your balance: **£10, converted into your organisation's billing currency at the day's European Central Bank
        reference rate**. The charge and the event are created together: if your balance is too low, nothing is created
        and nothing is charged. Listings are **non-refundable** once published, including if you later cancel. A
        recurring class is one event per date. **There is no ``category_id``:** the category is determined from your
        title, description and venue name and returned in the response — preview it first if you want to see it before
        paying.

        Args:
            idempotency_key: A unique value per event, for example a UUID. Retrying with the same key and the same
                fields returns the original response and never charges twice.
            title: Up to 120 characters.
            description: Up to 5,000 characters.
            venue_name: Example: ``Bar Salsa``. Read, with the title and description, to determine the category.
            address: Street address of the venue.
            city: Example: ``London``
            country_code: ISO 3166-1 alpha-2. Example: ``GB`` (not UK).
            location: Latitude first, then longitude, of the venue. Example: ``51.5133``, ``-0.1300``. **Coordinates are
                required and an address is not a substitute.** Every member sees how far the venue is from them, and
                that distance orders the list and drives the radius filter. ``address`` and ``city`` are shown to
                members but are never converted to coordinates on our side.
            starts_at: ISO 8601, UTC only. Must be in the future and no more than 5 years ahead. Example:
                ``2027-10-16T18:30:00Z``
            ends_at: ISO 8601, UTC only. Must be after ``starts_at``.
            url: **Required.** The http(s) address of your own booking page. Members tap through to it to book; Agilis
                does not sell tickets. An event cannot be published without one.
            payment_method: ``B`` — pay from your balance. Payment by Stripe link is not available for events.
            environment: ``TEST`` or ``LIVE``. Must be your API key's own mode: a ``pk_live_`` key publishes LIVE events
                only, a ``pk_test_`` key TEST events only (HTTP 403 otherwise). A TEST event is validated, classified
                and moderated in full, including the balance check against your TEST balance, but is never charged,
                never invoiced and never shown to members.
            dry_run: Optional. ``true`` runs every check a real publish makes (the fields, LIVE availability, the Terms,
                the fee, the category, the image and its moderation, your balance and any spending limit) and gives the
                same answer, or the same refusal, that the publish would. On success it gives ``listing_fee``,
                ``amount_to_charge``, ``category``, and ``balance`` and ``balance_after`` (your own balance before and
                after), marked ``dry_run: true``. Nothing is created, stored or charged, and no ``Idempotency-Key`` is
                needed.
            advertised_name: The business name members see as “Listed by …” instead of your trading name. Up to 100
                characters; must not start with http://, https:// or www.; no HTML or line breaks. Omit or send empty to
                show your trading name. You must be authorised by the business you name.
            price_min: Ticket price, shown to members. Omit both to show no price (such events sort after priced ones
                when members sort by price). Send ``0`` for both to mark the event as free. Send the same value twice
                for a single price.
            price_max: Ticket price, shown to members. Omit both to show no price (such events sort after priced ones
                when members sort by price). Send ``0`` for both to mark the event as free. Send the same value twice
                for a single price.
            currency: Currency of the ticket price, one of https://www.agilis.dating/api-doc#eventCurrenciesSectionid.
                Required whenever a price is supplied. It describes the ticket price only and has no effect on what you
                are charged.
            image: JPG or PNG, detected from the file's content (not its name), up to **10 MB**, at least **1280 × 720**
                pixels. Members see events at 16:9: the image is scaled to fill a 16:9 frame with its centre kept and
                the overflow trimmed (a *centred cover crop*), never stretched or letterboxed. Pass ``crop[x]``,
                ``crop[y]``, ``crop[w]`` to choose the area yourself. If the area would be below 1280 × 720 the image is
                rejected rather than enlarged. Every image is decoded and re-encoded (so only a fresh copy is stored,
                with EXIF data including GPS removed), content-moderated, and scanned. Use ``POST /events/preview`` to
                see the result before paying.
            preview_token: From ``POST /events/preview``. Publishes exactly the image you previewed, with the crop you
                saw. Single-use.
            source_event_id: Reuse the image of one of your organisation's existing events, for example last week's
                class. The image is copied to the new event (not shared). Send ``crop[]`` on a later ``PATCH`` to
                re-frame it.
            crop_x: With ``image`` only: the 16:9 area to use. See Preview Event.
            crop_y: With ``image`` only: the 16:9 area to use. See Preview Event.
            crop_w: With ``image`` only: the 16:9 area to use. See Preview Event.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Event published. ``amount_charged`` and ``currency`` show what was taken from your balance, in your
                billing currency (0 for TEST); ``category`` is the category determined for it. A LIVE event appears in
                the app within a few minutes. E2: The image failed content moderation. Nothing was charged. Retry with
                the same Idempotency-Key and a different image. E3: Insufficient balance. Nothing was created. LIVE: top
                up in the Ad Portal. TEST: add free test funds with `POST /balance/test-funds
                <https://www.agilis.dating/api-doc#testFundsSection>`__ (MCP: ``add_test_funds``; no card, nothing
                charged). Then retry with the same Idempotency-Key. The TEST message says so: "Your Test balance is
                insufficient. Add free test funds with POST /balance/test-funds (MCP: add_test_funds) or in the Ad
                Portal under Balance, then try again." (see `Add Test Funds
                <https://www.agilis.dating/api-doc#testFundsSection>`__). E17: LIVE only: this would go over one of your
                organisation's spending limits (for one listing, a day or a month, the organisation's or the API key
                owner's own). Nothing was created or charged. ``limit`` gives ``applies_to`` (``organisation`` or
                ``person``), ``period`` (``listing``, ``day`` or ``month``), ``amount``, ``spent``, ``price``,
                ``currency``, ``resets_at`` (UTC, ``null`` for one listing) and ``time_zone``. An Org Admin sets limits
                in the Ad Portal under Settings. A dry run returns the same.

        Raises:
            ApiError: E1: Missing or invalid input: no ``url``; no image source, or more than one; a ``starts_at`` in
                the past, ``ends_at`` before ``starts_at``, or more than 5 years ahead; bad ``country_code``; a price
                without a ``currency``, or a currency not in ``GET /event-currencies``; an image that is too large, too
                small, not a JPEG/PNG, or whose crop area is below 1280 × 720; an invalid, used or expired
                ``preview_token``; a ``source_event_id`` that is not yours; an ``advertised_name`` over 100 characters,
                starting with http://, https:// or www., or containing HTML or a line break. The ``message`` says which.
                E6: Your organisation's billing currency cannot be billed right now. Nothing was created or charged. The
                message is either ``Your organisation's currency (XYZ) is not one Agilis bills in. An Org Admin can
                choose a supported billing currency in the Ad Portal. You have not been charged. The event has not been
                created.`` or ``Prices in XYZ are temporarily unavailable because the exchange rate is out of date.
                Please try again later. You have not been charged. The event has not been created.``, with your currency
                code in place of XYZ. Invalid or missing API key, or a disabled account. Every bad key gets the same
                401. E7: LIVE publishing is temporarily unavailable. Nothing was created or charged. Retry later with
                the same Idempotency-Key. E9: Your organisation has not accepted the current Agilis Advertising Terms
                and Conditions. Nothing was created or charged. An Org Admin must accept them in the Ad Portal
                (`adportal.agilis.dating <https://adportal.agilis.dating>`__); then retry with the same Idempotency-Key.
                Editing, rescheduling, cancelling and deleting existing events are not affected. E1: ``environment`` is
                not your API key's mode. Nothing was created or charged. A request with this Idempotency-Key is still
                being processed. This Idempotency-Key was already used with different fields. Rate limit exceeded (60
                requests a minute per API key, or repeated invalid keys): wait for the number of seconds in Retry-After.
                ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            await self._with_raw_response.publish_event(
                idempotency_key,
                title,
                description,
                venue_name,
                address,
                city,
                country_code,
                location,
                starts_at,
                ends_at,
                url,
                payment_method,
                environment,
                dry_run=dry_run,
                advertised_name=advertised_name,
                price_min=price_min,
                price_max=price_max,
                currency=currency,
                image=image,
                preview_token=preview_token,
                source_event_id=source_event_id,
                crop_x=crop_x,
                crop_y=crop_y,
                crop_w=crop_w,
                request_options=request_options,
            ),
        )

    async def reschedule_event(
        self,
        event_id: int,
        body: EventsRescheduleRequest | EventsRescheduleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EventsRescheduleResponse:
        """Moves a published event to a new date, at no charge. Within a few minutes the app shows the new date, and
        anyone who had accepted an invitation to the event is asked to confirm again, because nobody has agreed to the
        new date yet. **You are responsible for informing everyone who booked through your own booking system** of the
        change and the reason for it; Agilis may notify its members but does not guarantee it, and is not responsible
        for communication about your event. Use this rather than cancelling and publishing again.

        Args:
            event_id: Path parameter. Example: ``3104``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Event rescheduled. E2: The event has already ended or been cancelled and cannot be amended.

        Raises:
            ApiError: E1: Invalid or unchanged dates. Invalid or missing API key, or a disabled account. Every bad key
                gets the same 401. E1: The event was not found on this account (HTTP 404). Rate limit exceeded (60
                requests a minute per API key, or repeated invalid keys): wait for the number of seconds in Retry-After.
                ``error`` is ``ReturnCode | RawError``."""
        return unwrap(await self._with_raw_response.reschedule_event(event_id, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEventsWithRawResponse:
        return self._with_raw_response


class EventsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_event(
        self, event_id: int, *, dry_run: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EventsCancelResponse, CancelEventErrorBody]:
        """Cancels a published event. **Irreversible, and the listing fee is not refunded.** Within a few minutes the
        app marks it cancelled and every open or accepted invitation to it is cancelled. **You are responsible for
        informing everyone who booked through your own booking system**; Agilis may notify its members but does not
        guarantee it. Please cancel rather than leaving a listing up for an event that is not running, so nobody turns
        up to a closed door. No request body.

        Args:
            event_id: Path parameter. Example: ``3104``
            dry_run: Optional. ``true`` checks that the event can be cancelled and answers ``dry_run: true``. Nothing
                changes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/events/{event_id}/cancel"),
            path_params=[param[int]("event_id", event_id)],
            query_params=[param[bool | None]("dry_run", dry_run)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[EventsCancelResponse],
            error_mapper=cancel_event_error_mapper,
            request_options=request_options,
        )

    def delete_event(
        self, event_id: int, *, dry_run: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EventsResponseDeleteEvent, DeleteEventErrorBody]:
        """Removes an event that no member has interacted with yet, for example one published by mistake. Once any
        member has marked themselves as going, invited someone, or opened your booking page, the event can no longer be
        deleted: cancel it instead, so those members are told. Deleting does not return the listing fee.

        Args:
            event_id: Path parameter. Example: ``3104``
            dry_run: Optional. ``true`` checks that the event can be deleted and answers ``dry_run: true`` (or ``E5`` if
                members have interacted). Nothing changes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/events/{event_id}"),
            path_params=[param[int]("event_id", event_id)],
            query_params=[param[bool | None]("dry_run", dry_run)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[EventsResponseDeleteEvent],
            error_mapper=delete_event_error_mapper,
            request_options=request_options,
        )

    def edit_event(
        self,
        event_id: int,
        *,
        title: str | None = None,
        description: str | None = None,
        url: str | None = None,
        advertised_name: str | None = None,
        venue_name: str | None = None,
        address: str | None = None,
        city: str | None = None,
        country_code: str | None = None,
        location: str | None = None,
        price_min: str | None = None,
        price_max: str | None = None,
        currency: str | None = None,
        image: FileInput | None = None,
        preview_token: str | None = None,
        source_event_id: str | None = None,
        crop_x: int | None = None,
        crop_y: int | None = None,
        crop_w: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EventsResponseEditEvent, EditEventErrorBody]:
        """Changes a published event, **free of charge**. Send only the fields to change. Editable: title, description,
        booking page, ticket price, venue and image. **Not dates** — use Reschedule. A wording change re-determines the
        category, which the response returns; preview first if you want to see it. A new image goes through the same
        checks as on publish and is stored at new URLs (invitations already sent keep the picture they were sent with).
        Members see the change within a few minutes. When uploading a file, send the request as ``POST`` with the header
        ``X-HTTP-Method-Override: PATCH``, because file uploads need a POST body. **You remain responsible for telling
        everyone who booked through your own booking system** about any change; Agilis may notify its members but does
        not guarantee it.

        Args:
            event_id: Path parameter. Example: ``3104``
            title: Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send
                ``advertised_name`` empty to go back to your trading name. Changing only the name does not change the
                category and notifies nobody.
            description: Same rules as on publish. Changing the venue tells members who are going that the venue
                changed. Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not
                change the category and notifies nobody.
            url: Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send
                ``advertised_name`` empty to go back to your trading name. Changing only the name does not change the
                category and notifies nobody.
            advertised_name: Same rules as on publish. Changing the venue tells members who are going that the venue
                changed. Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not
                change the category and notifies nobody.
            venue_name: Same rules as on publish. Changing the venue tells members who are going that the venue changed.
                Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not change
                the category and notifies nobody.
            address: Same rules as on publish. Changing the venue tells members who are going that the venue changed.
                Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not change
                the category and notifies nobody.
            city: Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send
                ``advertised_name`` empty to go back to your trading name. Changing only the name does not change the
                category and notifies nobody.
            country_code: Same rules as on publish. Changing the venue tells members who are going that the venue
                changed. Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not
                change the category and notifies nobody.
            location: Same rules as on publish. Changing the venue tells members who are going that the venue changed.
                Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not change
                the category and notifies nobody.
            price_min: A price change must send all three (all blank to show no price).
            price_max: A price change must send all three (all blank to show no price).
            currency: A price change must send all three (all blank to show no price).
            image: A replacement picture. Same rules as on publish; moderated.
            preview_token: Alternatives to ``image``, as on publish.
            source_event_id: Alternatives to ``image``, as on publish.
            crop_x: On its own: re-frame the existing image from the stored original, with no re-upload. With ``image``:
                the area of the new picture.
            crop_y: On its own: re-frame the existing image from the stored original, with no re-upload. With ``image``:
                the area of the new picture.
            crop_w: On its own: re-frame the existing image from the stored original, with no re-upload. With ``image``:
                the area of the new picture.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/events/{event_id}"),
            path_params=[param[int]("event_id", event_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=multipart_body(
                param[str | None]("title", title),
                param[str | None]("description", description),
                param[str | None]("url", url),
                param[str | None]("advertised_name", advertised_name),
                param[str | None]("venue_name", venue_name),
                param[str | None]("address", address),
                param[str | None]("city", city),
                param[str | None]("country_code", country_code),
                param[str | None]("location", location),
                param[str | None]("price_min", price_min),
                param[str | None]("price_max", price_max),
                param[str | None]("currency", currency),
                file_part("image", image) if image is not None else None,
                param[str | None]("preview_token", preview_token),
                param[str | None]("source_event_id", source_event_id),
                param[int | None]("crop[x]", crop_x),
                param[int | None]("crop[y]", crop_y),
                param[int | None]("crop[w]", crop_w),
            ),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[EventsResponseEditEvent],
            error_mapper=edit_event_error_mapper,
            request_options=request_options,
        )

    def get_event(
        self, event_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Event, GetEventErrorBody]:
        """One event: the same fields as the list, plus what it cost (``listing_price``, ``billing_currency``,
        ``invoice_id``), whether you may change it (``can_manage``, ``can_delete``), whether members have interacted
        with it, the stored image's size and crop (``image_master``), and its ``history``: every action taken on it, by
        whom and when.

        Args:
            event_id: Path parameter. Example: ``3104``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/events/{event_id}"),
            path_params=[param[int]("event_id", event_id)],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[Event],
            error_mapper=get_event_error_mapper,
            request_options=request_options,
        )

    def get_event_analytics(
        self, event_id: int, interval: IntervalOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EventsAnalyticsResponse, GetEventAnalyticsErrorBody]:
        """Returns engagement for one event over the requested interval. Figures are refreshed every few minutes;
        ``as_of`` says when, and is ``null`` until the first member interaction.

        Args:
            event_id: Path parameter. Example: ``3104``
            interval: One of ``24h``, ``7d``, ``30d``, ``60d``, ``90d`` or ``all``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/events/{event_id}/analytics"),
            path_params=[param[int]("event_id", event_id)],
            query_params=[param[IntervalOrStr]("interval", interval)],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[EventsAnalyticsResponse],
            error_mapper=get_event_analytics_error_mapper,
            request_options=request_options,
        )

    def get_event_config(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EventConfigResponse, GetEventConfigErrorBody]:
        """What publishing costs, your own balance (the API key owner's, which pays for what you publish) and the
        Organisation total, whether LIVE publishing is open, the accepted currencies and the image limits. Useful before
        a publish, or to show the fee in your own system. ``listing_fee`` is £10 converted at the day's European Central
        Bank reference rate into your organisation's billing currency (``currency``); ``exchange_rate_per_gbp`` is the
        rate used and ``exchange_rate_date`` its date (``1`` and ``null`` for GBP). All three are ``null`` when your
        billing currency cannot be billed right now (see ``E6`` on Publish Event). ``environment`` is your API key's
        mode (``TEST`` or ``LIVE``), and ``balance`` and ``organisation_balance`` are the balances for that mode: **TEST
        and LIVE balances are separate**, so a TEST key never shows the LIVE balance.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/event-config"),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[EventConfigResponse],
            error_mapper=get_event_config_error_mapper,
            request_options=request_options,
        )

    def list_event_categories(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EventCategoriesResponse, ListEventCategoriesErrorBody]:
        """Returns the Agilis event categories, **for display**: for example to label an event in your own system with
        the category the API chose for it. It is not an input. The category of an event is determined from its title,
        description and venue name (see `Preview Event <https://www.agilis.dating/api-doc#previewEventSectionid>`__).
        Names are returned in the language of your ``Accept-Language`` header, falling back to English.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/event-categories"),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[EventCategoriesResponse],
            error_mapper=list_event_categories_error_mapper,
            request_options=request_options,
        )

    def list_event_currencies(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EventCurrenciesResponse, ListEventCurrenciesErrorBody]:
        """The currency codes a ticket price may be quoted in: every currency with an exchange rate on file, which is
        what lets the app sort events by price across currencies. Use one of these for ``currency`` on publish and edit.
        This is the currency members see on the price pill; it has no effect on what you are charged.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/event-currencies"),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[EventCurrenciesResponse],
            error_mapper=list_event_currencies_error_mapper,
            request_options=request_options,
        )

    def list_events(
        self,
        environment: EnvironmentListEventsOrStr,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        event_status: EventStatusOrStr | None = None,
        owner_user_id: int | None = None,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EventsResponseListEvents, ListEventsErrorBody]:
        """Returns events, newest first, with cursor pagination in the same envelope as ``GET /offers``. **Who sees
        what:** an organisation admin's key sees every event in the organisation, whoever created it; a developer's key
        sees the whole organisation's events read-only; an advertiser's key sees its own. ``attendees`` is always a
        **band** (``<10``, ``10-25``, ``26-50``, ``50+``), never an exact number: member privacy comes first, and an
        exact count on a small event would let attendance be inferred.

        Args:
            environment: ``test`` or ``live``. Case-insensitive. Must be your API key's own mode.
            limit: Between 1 and 100. Default ``20``.
            cursor: The ``next_cursor`` from the previous page.
            event_status: One of ``upcoming``, ``scheduled``, ``rescheduled``, ``cancelled`` or ``ended``.
            owner_user_id: Organisation admins: only the events created by this user.
            created_after: ISO 8601, UTC only.
            created_before: ISO 8601, UTC only.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/events"),
            query_params=[
                param[EnvironmentListEventsOrStr]("environment", environment),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[EventStatusOrStr | None]("event_status", event_status),
                param[int | None]("owner_user_id", owner_user_id),
                param[RFC3339DateTime | None]("created_after", created_after),
                param[RFC3339DateTime | None]("created_before", created_before),
            ],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[EventsResponseListEvents],
            error_mapper=list_events_error_mapper,
            request_options=request_options,
        )

    def preview_event(
        self,
        title: str,
        description: str,
        venue_name: str,
        address: str,
        city: str,
        country_code: str,
        location: list[float],
        starts_at: RFC3339DateTime,
        ends_at: RFC3339DateTime,
        url: str,
        environment: EnvironmentModelOrStr,
        *,
        advertised_name: str | None = None,
        price_min: float | None = None,
        price_max: float | None = None,
        currency: str | None = None,
        image: FileInput | None = None,
        crop_x: int | None = None,
        crop_y: int | None = None,
        crop_w: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EventsPreviewResponse, PreviewEventErrorBody]:
        """Shows you what ``POST /events`` would do, **without publishing or charging**: the category your wording will
        get, the fee and your balance, and — if you include an image — the processed picture with its 16:9 crop applied,
        plus a ``preview_token`` that ``POST /events`` accepts instead of the file, so the published image is
        byte-for-byte the one you saw. Same fields as ``POST /events``; ``image`` and ``payment_method`` are optional
        and no ``Idempotency-Key`` is needed. A rejected image returns ``E2`` here, before any payment. **Rate-limited**
        per organisation (60 previews per hour): each preview costs an image check and a classification.

        Args:
            title: Up to 120 characters.
            description: Up to 5,000 characters.
            venue_name: Example: ``Bar Salsa``. Read, with the title and description, to determine the category.
            address: Street address of the venue.
            city: Example: ``London``
            country_code: ISO 3166-1 alpha-2. Example: ``GB`` (not UK).
            location: Latitude first, then longitude, of the venue. Example: ``51.5133``, ``-0.1300``. **Coordinates are
                required and an address is not a substitute.** Every member sees how far the venue is from them, and
                that distance orders the list and drives the radius filter. ``address`` and ``city`` are shown to
                members but are never converted to coordinates on our side.
            starts_at: ISO 8601, UTC only. Must be in the future and no more than 5 years ahead. Example:
                ``2027-10-16T18:30:00Z``
            ends_at: ISO 8601, UTC only. Must be after ``starts_at``.
            url: **Required.** The http(s) address of your own booking page. Members tap through to it to book; Agilis
                does not sell tickets. An event cannot be published without one.
            environment: ``TEST`` or ``LIVE``. Must be your API key's own mode (HTTP 403 otherwise). Decides whether
                ``balance_after`` subtracts the fee; ``balance`` is the balance for that mode.
            advertised_name: The business name members see as “Listed by …” instead of your trading name. Up to 100
                characters; must not start with http://, https:// or www.; no HTML or line breaks. Omit or send empty to
                show your trading name. You must be authorised by the business you name.
            price_min: Ticket price, shown to members. Omit both to show no price (such events sort after priced ones
                when members sort by price). Send ``0`` for both to mark the event as free. Send the same value twice
                for a single price.
            price_max: Ticket price, shown to members. Omit both to show no price (such events sort after priced ones
                when members sort by price). Send ``0`` for both to mark the event as free. Send the same value twice
                for a single price.
            currency: Currency of the ticket price, one of https://www.agilis.dating/api-doc#eventCurrenciesSectionid.
                Required whenever a price is supplied. It describes the ticket price only and has no effect on what you
                are charged.
            image: JPG or PNG, detected from the file's content (not its name), up to **10 MB**, at least **1280 × 720**
                pixels. Members see events at 16:9: the image is scaled to fill a 16:9 frame with its centre kept and
                the overflow trimmed (a *centred cover crop*), never stretched or letterboxed. Pass ``crop[x]``,
                ``crop[y]``, ``crop[w]`` to choose the area yourself. If the area would be below 1280 × 720 the image is
                rejected rather than enlarged. Every image is decoded and re-encoded (so only a fresh copy is stored,
                with EXIF data including GPS removed), content-moderated, and scanned. Use ``POST /events/preview`` to
                see the result before paying.
            crop_x: With ``image``: the top-left corner and width, in pixels of the uploaded image, of the 16:9 area to
                use. The height is derived. Minimum width 1280. Omit for the centred cover crop.
            crop_y: With ``image``: the top-left corner and width, in pixels of the uploaded image, of the 16:9 area to
                use. The height is derived. Minimum width 1280. Omit for the centred cover crop.
            crop_w: With ``image``: the top-left corner and width, in pixels of the uploaded image, of the 16:9 area to
                use. The height is derived. Minimum width 1280. Omit for the centred cover crop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/events/preview"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=multipart_body(
                param[str]("title", title),
                param[str]("description", description),
                param[str]("venue_name", venue_name),
                param[str]("address", address),
                param[str]("city", city),
                param[str]("country_code", country_code),
                param[list[float]]("location", location),
                param[RFC3339DateTime]("starts_at", starts_at),
                param[RFC3339DateTime]("ends_at", ends_at),
                param[str]("url", url),
                param[EnvironmentModelOrStr]("environment", environment),
                param[str | None]("advertised_name", advertised_name),
                param[float | None]("price_min", price_min),
                param[float | None]("price_max", price_max),
                param[str | None]("currency", currency),
                file_part("image", image) if image is not None else None,
                param[int | None]("crop[x]", crop_x),
                param[int | None]("crop[y]", crop_y),
                param[int | None]("crop[w]", crop_w),
            ),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[EventsPreviewResponse],
            error_mapper=preview_event_error_mapper,
            request_options=request_options,
        )

    def publish_event(
        self,
        idempotency_key: str,
        title: str,
        description: str,
        venue_name: str,
        address: str,
        city: str,
        country_code: str,
        location: list[float],
        starts_at: RFC3339DateTime,
        ends_at: RFC3339DateTime,
        url: str,
        payment_method: PaymentMethodOrStr,
        environment: EnvironmentPublishEventOrStr,
        *,
        dry_run: bool | None = None,
        advertised_name: str | None = None,
        price_min: float | None = None,
        price_max: float | None = None,
        currency: str | None = None,
        image: FileInput | None = None,
        preview_token: str | None = None,
        source_event_id: int | None = None,
        crop_x: int | None = None,
        crop_y: int | None = None,
        crop_w: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EventsResponse, PublishEventErrorBody]:
        """Publishes one dated event. Sent as ``multipart/form-data``. Publishing costs one flat price, deducted from
        your balance: **£10, converted into your organisation's billing currency at the day's European Central Bank
        reference rate**. The charge and the event are created together: if your balance is too low, nothing is created
        and nothing is charged. Listings are **non-refundable** once published, including if you later cancel. A
        recurring class is one event per date. **There is no ``category_id``:** the category is determined from your
        title, description and venue name and returned in the response — preview it first if you want to see it before
        paying.

        Args:
            idempotency_key: A unique value per event, for example a UUID. Retrying with the same key and the same
                fields returns the original response and never charges twice.
            title: Up to 120 characters.
            description: Up to 5,000 characters.
            venue_name: Example: ``Bar Salsa``. Read, with the title and description, to determine the category.
            address: Street address of the venue.
            city: Example: ``London``
            country_code: ISO 3166-1 alpha-2. Example: ``GB`` (not UK).
            location: Latitude first, then longitude, of the venue. Example: ``51.5133``, ``-0.1300``. **Coordinates are
                required and an address is not a substitute.** Every member sees how far the venue is from them, and
                that distance orders the list and drives the radius filter. ``address`` and ``city`` are shown to
                members but are never converted to coordinates on our side.
            starts_at: ISO 8601, UTC only. Must be in the future and no more than 5 years ahead. Example:
                ``2027-10-16T18:30:00Z``
            ends_at: ISO 8601, UTC only. Must be after ``starts_at``.
            url: **Required.** The http(s) address of your own booking page. Members tap through to it to book; Agilis
                does not sell tickets. An event cannot be published without one.
            payment_method: ``B`` — pay from your balance. Payment by Stripe link is not available for events.
            environment: ``TEST`` or ``LIVE``. Must be your API key's own mode: a ``pk_live_`` key publishes LIVE events
                only, a ``pk_test_`` key TEST events only (HTTP 403 otherwise). A TEST event is validated, classified
                and moderated in full, including the balance check against your TEST balance, but is never charged,
                never invoiced and never shown to members.
            dry_run: Optional. ``true`` runs every check a real publish makes (the fields, LIVE availability, the Terms,
                the fee, the category, the image and its moderation, your balance and any spending limit) and gives the
                same answer, or the same refusal, that the publish would. On success it gives ``listing_fee``,
                ``amount_to_charge``, ``category``, and ``balance`` and ``balance_after`` (your own balance before and
                after), marked ``dry_run: true``. Nothing is created, stored or charged, and no ``Idempotency-Key`` is
                needed.
            advertised_name: The business name members see as “Listed by …” instead of your trading name. Up to 100
                characters; must not start with http://, https:// or www.; no HTML or line breaks. Omit or send empty to
                show your trading name. You must be authorised by the business you name.
            price_min: Ticket price, shown to members. Omit both to show no price (such events sort after priced ones
                when members sort by price). Send ``0`` for both to mark the event as free. Send the same value twice
                for a single price.
            price_max: Ticket price, shown to members. Omit both to show no price (such events sort after priced ones
                when members sort by price). Send ``0`` for both to mark the event as free. Send the same value twice
                for a single price.
            currency: Currency of the ticket price, one of https://www.agilis.dating/api-doc#eventCurrenciesSectionid.
                Required whenever a price is supplied. It describes the ticket price only and has no effect on what you
                are charged.
            image: JPG or PNG, detected from the file's content (not its name), up to **10 MB**, at least **1280 × 720**
                pixels. Members see events at 16:9: the image is scaled to fill a 16:9 frame with its centre kept and
                the overflow trimmed (a *centred cover crop*), never stretched or letterboxed. Pass ``crop[x]``,
                ``crop[y]``, ``crop[w]`` to choose the area yourself. If the area would be below 1280 × 720 the image is
                rejected rather than enlarged. Every image is decoded and re-encoded (so only a fresh copy is stored,
                with EXIF data including GPS removed), content-moderated, and scanned. Use ``POST /events/preview`` to
                see the result before paying.
            preview_token: From ``POST /events/preview``. Publishes exactly the image you previewed, with the crop you
                saw. Single-use.
            source_event_id: Reuse the image of one of your organisation's existing events, for example last week's
                class. The image is copied to the new event (not shared). Send ``crop[]`` on a later ``PATCH`` to
                re-frame it.
            crop_x: With ``image`` only: the 16:9 area to use. See Preview Event.
            crop_y: With ``image`` only: the 16:9 area to use. See Preview Event.
            crop_w: With ``image`` only: the 16:9 area to use. See Preview Event.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/events"),
            query_params=[param[bool | None]("dry_run", dry_run)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=multipart_body(
                param[str]("title", title),
                param[str]("description", description),
                param[str]("venue_name", venue_name),
                param[str]("address", address),
                param[str]("city", city),
                param[str]("country_code", country_code),
                param[list[float]]("location", location),
                param[RFC3339DateTime]("starts_at", starts_at),
                param[RFC3339DateTime]("ends_at", ends_at),
                param[str]("url", url),
                param[PaymentMethodOrStr]("payment_method", payment_method),
                param[EnvironmentPublishEventOrStr]("environment", environment),
                param[str | None]("advertised_name", advertised_name),
                param[float | None]("price_min", price_min),
                param[float | None]("price_max", price_max),
                param[str | None]("currency", currency),
                file_part("image", image) if image is not None else None,
                param[str | None]("preview_token", preview_token),
                param[int | None]("source_event_id", source_event_id),
                param[int | None]("crop[x]", crop_x),
                param[int | None]("crop[y]", crop_y),
                param[int | None]("crop[w]", crop_w),
            ),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[EventsResponse],
            error_mapper=publish_event_error_mapper,
            request_options=request_options,
        )

    def reschedule_event(
        self,
        event_id: int,
        body: EventsRescheduleRequest | EventsRescheduleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EventsRescheduleResponse, RescheduleEventErrorBody]:
        """Moves a published event to a new date, at no charge. Within a few minutes the app shows the new date, and
        anyone who had accepted an invitation to the event is asked to confirm again, because nobody has agreed to the
        new date yet. **You are responsible for informing everyone who booked through your own booking system** of the
        change and the reason for it; Agilis may notify its members but does not guarantee it, and is not responsible
        for communication about your event. Use this rather than cancelling and publishing again.

        Args:
            event_id: Path parameter. Example: ``3104``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/events/{event_id}/reschedule"),
            path_params=[param[int]("event_id", event_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventsRescheduleRequest | EventsRescheduleRequestDict](body),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[EventsRescheduleResponse],
            error_mapper=reschedule_event_error_mapper,
            request_options=request_options,
        )


class AsyncEventsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_event(
        self, event_id: int, *, dry_run: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EventsCancelResponse, CancelEventErrorBody]:
        """Cancels a published event. **Irreversible, and the listing fee is not refunded.** Within a few minutes the
        app marks it cancelled and every open or accepted invitation to it is cancelled. **You are responsible for
        informing everyone who booked through your own booking system**; Agilis may notify its members but does not
        guarantee it. Please cancel rather than leaving a listing up for an event that is not running, so nobody turns
        up to a closed door. No request body.

        Args:
            event_id: Path parameter. Example: ``3104``
            dry_run: Optional. ``true`` checks that the event can be cancelled and answers ``dry_run: true``. Nothing
                changes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/events/{event_id}/cancel"),
            path_params=[param[int]("event_id", event_id)],
            query_params=[param[bool | None]("dry_run", dry_run)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[EventsCancelResponse],
            error_mapper=cancel_event_error_mapper,
            request_options=request_options,
        )

    async def delete_event(
        self, event_id: int, *, dry_run: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EventsResponseDeleteEvent, DeleteEventErrorBody]:
        """Removes an event that no member has interacted with yet, for example one published by mistake. Once any
        member has marked themselves as going, invited someone, or opened your booking page, the event can no longer be
        deleted: cancel it instead, so those members are told. Deleting does not return the listing fee.

        Args:
            event_id: Path parameter. Example: ``3104``
            dry_run: Optional. ``true`` checks that the event can be deleted and answers ``dry_run: true`` (or ``E5`` if
                members have interacted). Nothing changes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/events/{event_id}"),
            path_params=[param[int]("event_id", event_id)],
            query_params=[param[bool | None]("dry_run", dry_run)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[EventsResponseDeleteEvent],
            error_mapper=delete_event_error_mapper,
            request_options=request_options,
        )

    async def edit_event(
        self,
        event_id: int,
        *,
        title: str | None = None,
        description: str | None = None,
        url: str | None = None,
        advertised_name: str | None = None,
        venue_name: str | None = None,
        address: str | None = None,
        city: str | None = None,
        country_code: str | None = None,
        location: str | None = None,
        price_min: str | None = None,
        price_max: str | None = None,
        currency: str | None = None,
        image: AsyncFileInput | None = None,
        preview_token: str | None = None,
        source_event_id: str | None = None,
        crop_x: int | None = None,
        crop_y: int | None = None,
        crop_w: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EventsResponseEditEvent, EditEventErrorBody]:
        """Changes a published event, **free of charge**. Send only the fields to change. Editable: title, description,
        booking page, ticket price, venue and image. **Not dates** — use Reschedule. A wording change re-determines the
        category, which the response returns; preview first if you want to see it. A new image goes through the same
        checks as on publish and is stored at new URLs (invitations already sent keep the picture they were sent with).
        Members see the change within a few minutes. When uploading a file, send the request as ``POST`` with the header
        ``X-HTTP-Method-Override: PATCH``, because file uploads need a POST body. **You remain responsible for telling
        everyone who booked through your own booking system** about any change; Agilis may notify its members but does
        not guarantee it.

        Args:
            event_id: Path parameter. Example: ``3104``
            title: Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send
                ``advertised_name`` empty to go back to your trading name. Changing only the name does not change the
                category and notifies nobody.
            description: Same rules as on publish. Changing the venue tells members who are going that the venue
                changed. Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not
                change the category and notifies nobody.
            url: Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send
                ``advertised_name`` empty to go back to your trading name. Changing only the name does not change the
                category and notifies nobody.
            advertised_name: Same rules as on publish. Changing the venue tells members who are going that the venue
                changed. Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not
                change the category and notifies nobody.
            venue_name: Same rules as on publish. Changing the venue tells members who are going that the venue changed.
                Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not change
                the category and notifies nobody.
            address: Same rules as on publish. Changing the venue tells members who are going that the venue changed.
                Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not change
                the category and notifies nobody.
            city: Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send
                ``advertised_name`` empty to go back to your trading name. Changing only the name does not change the
                category and notifies nobody.
            country_code: Same rules as on publish. Changing the venue tells members who are going that the venue
                changed. Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not
                change the category and notifies nobody.
            location: Same rules as on publish. Changing the venue tells members who are going that the venue changed.
                Send ``advertised_name`` empty to go back to your trading name. Changing only the name does not change
                the category and notifies nobody.
            price_min: A price change must send all three (all blank to show no price).
            price_max: A price change must send all three (all blank to show no price).
            currency: A price change must send all three (all blank to show no price).
            image: A replacement picture. Same rules as on publish; moderated.
            preview_token: Alternatives to ``image``, as on publish.
            source_event_id: Alternatives to ``image``, as on publish.
            crop_x: On its own: re-frame the existing image from the stored original, with no re-upload. With ``image``:
                the area of the new picture.
            crop_y: On its own: re-frame the existing image from the stored original, with no re-upload. With ``image``:
                the area of the new picture.
            crop_w: On its own: re-frame the existing image from the stored original, with no re-upload. With ``image``:
                the area of the new picture.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/events/{event_id}"),
            path_params=[param[int]("event_id", event_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=multipart_body(
                param[str | None]("title", title),
                param[str | None]("description", description),
                param[str | None]("url", url),
                param[str | None]("advertised_name", advertised_name),
                param[str | None]("venue_name", venue_name),
                param[str | None]("address", address),
                param[str | None]("city", city),
                param[str | None]("country_code", country_code),
                param[str | None]("location", location),
                param[str | None]("price_min", price_min),
                param[str | None]("price_max", price_max),
                param[str | None]("currency", currency),
                file_part("image", image) if image is not None else None,
                param[str | None]("preview_token", preview_token),
                param[str | None]("source_event_id", source_event_id),
                param[int | None]("crop[x]", crop_x),
                param[int | None]("crop[y]", crop_y),
                param[int | None]("crop[w]", crop_w),
            ),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[EventsResponseEditEvent],
            error_mapper=edit_event_error_mapper,
            request_options=request_options,
        )

    async def get_event(
        self, event_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Event, GetEventErrorBody]:
        """One event: the same fields as the list, plus what it cost (``listing_price``, ``billing_currency``,
        ``invoice_id``), whether you may change it (``can_manage``, ``can_delete``), whether members have interacted
        with it, the stored image's size and crop (``image_master``), and its ``history``: every action taken on it, by
        whom and when.

        Args:
            event_id: Path parameter. Example: ``3104``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/events/{event_id}"),
            path_params=[param[int]("event_id", event_id)],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[Event],
            error_mapper=get_event_error_mapper,
            request_options=request_options,
        )

    async def get_event_analytics(
        self, event_id: int, interval: IntervalOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EventsAnalyticsResponse, GetEventAnalyticsErrorBody]:
        """Returns engagement for one event over the requested interval. Figures are refreshed every few minutes;
        ``as_of`` says when, and is ``null`` until the first member interaction.

        Args:
            event_id: Path parameter. Example: ``3104``
            interval: One of ``24h``, ``7d``, ``30d``, ``60d``, ``90d`` or ``all``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/events/{event_id}/analytics"),
            path_params=[param[int]("event_id", event_id)],
            query_params=[param[IntervalOrStr]("interval", interval)],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[EventsAnalyticsResponse],
            error_mapper=get_event_analytics_error_mapper,
            request_options=request_options,
        )

    async def get_event_config(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EventConfigResponse, GetEventConfigErrorBody]:
        """What publishing costs, your own balance (the API key owner's, which pays for what you publish) and the
        Organisation total, whether LIVE publishing is open, the accepted currencies and the image limits. Useful before
        a publish, or to show the fee in your own system. ``listing_fee`` is £10 converted at the day's European Central
        Bank reference rate into your organisation's billing currency (``currency``); ``exchange_rate_per_gbp`` is the
        rate used and ``exchange_rate_date`` its date (``1`` and ``null`` for GBP). All three are ``null`` when your
        billing currency cannot be billed right now (see ``E6`` on Publish Event). ``environment`` is your API key's
        mode (``TEST`` or ``LIVE``), and ``balance`` and ``organisation_balance`` are the balances for that mode: **TEST
        and LIVE balances are separate**, so a TEST key never shows the LIVE balance.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/event-config"),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[EventConfigResponse],
            error_mapper=get_event_config_error_mapper,
            request_options=request_options,
        )

    async def list_event_categories(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EventCategoriesResponse, ListEventCategoriesErrorBody]:
        """Returns the Agilis event categories, **for display**: for example to label an event in your own system with
        the category the API chose for it. It is not an input. The category of an event is determined from its title,
        description and venue name (see `Preview Event <https://www.agilis.dating/api-doc#previewEventSectionid>`__).
        Names are returned in the language of your ``Accept-Language`` header, falling back to English.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/event-categories"),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[EventCategoriesResponse],
            error_mapper=list_event_categories_error_mapper,
            request_options=request_options,
        )

    async def list_event_currencies(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EventCurrenciesResponse, ListEventCurrenciesErrorBody]:
        """The currency codes a ticket price may be quoted in: every currency with an exchange rate on file, which is
        what lets the app sort events by price across currencies. Use one of these for ``currency`` on publish and edit.
        This is the currency members see on the price pill; it has no effect on what you are charged.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/event-currencies"),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[EventCurrenciesResponse],
            error_mapper=list_event_currencies_error_mapper,
            request_options=request_options,
        )

    async def list_events(
        self,
        environment: EnvironmentListEventsOrStr,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        event_status: EventStatusOrStr | None = None,
        owner_user_id: int | None = None,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EventsResponseListEvents, ListEventsErrorBody]:
        """Returns events, newest first, with cursor pagination in the same envelope as ``GET /offers``. **Who sees
        what:** an organisation admin's key sees every event in the organisation, whoever created it; a developer's key
        sees the whole organisation's events read-only; an advertiser's key sees its own. ``attendees`` is always a
        **band** (``<10``, ``10-25``, ``26-50``, ``50+``), never an exact number: member privacy comes first, and an
        exact count on a small event would let attendance be inferred.

        Args:
            environment: ``test`` or ``live``. Case-insensitive. Must be your API key's own mode.
            limit: Between 1 and 100. Default ``20``.
            cursor: The ``next_cursor`` from the previous page.
            event_status: One of ``upcoming``, ``scheduled``, ``rescheduled``, ``cancelled`` or ``ended``.
            owner_user_id: Organisation admins: only the events created by this user.
            created_after: ISO 8601, UTC only.
            created_before: ISO 8601, UTC only.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/events"),
            query_params=[
                param[EnvironmentListEventsOrStr]("environment", environment),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[EventStatusOrStr | None]("event_status", event_status),
                param[int | None]("owner_user_id", owner_user_id),
                param[RFC3339DateTime | None]("created_after", created_after),
                param[RFC3339DateTime | None]("created_before", created_before),
            ],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[EventsResponseListEvents],
            error_mapper=list_events_error_mapper,
            request_options=request_options,
        )

    async def preview_event(
        self,
        title: str,
        description: str,
        venue_name: str,
        address: str,
        city: str,
        country_code: str,
        location: list[float],
        starts_at: RFC3339DateTime,
        ends_at: RFC3339DateTime,
        url: str,
        environment: EnvironmentModelOrStr,
        *,
        advertised_name: str | None = None,
        price_min: float | None = None,
        price_max: float | None = None,
        currency: str | None = None,
        image: AsyncFileInput | None = None,
        crop_x: int | None = None,
        crop_y: int | None = None,
        crop_w: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EventsPreviewResponse, PreviewEventErrorBody]:
        """Shows you what ``POST /events`` would do, **without publishing or charging**: the category your wording will
        get, the fee and your balance, and — if you include an image — the processed picture with its 16:9 crop applied,
        plus a ``preview_token`` that ``POST /events`` accepts instead of the file, so the published image is
        byte-for-byte the one you saw. Same fields as ``POST /events``; ``image`` and ``payment_method`` are optional
        and no ``Idempotency-Key`` is needed. A rejected image returns ``E2`` here, before any payment. **Rate-limited**
        per organisation (60 previews per hour): each preview costs an image check and a classification.

        Args:
            title: Up to 120 characters.
            description: Up to 5,000 characters.
            venue_name: Example: ``Bar Salsa``. Read, with the title and description, to determine the category.
            address: Street address of the venue.
            city: Example: ``London``
            country_code: ISO 3166-1 alpha-2. Example: ``GB`` (not UK).
            location: Latitude first, then longitude, of the venue. Example: ``51.5133``, ``-0.1300``. **Coordinates are
                required and an address is not a substitute.** Every member sees how far the venue is from them, and
                that distance orders the list and drives the radius filter. ``address`` and ``city`` are shown to
                members but are never converted to coordinates on our side.
            starts_at: ISO 8601, UTC only. Must be in the future and no more than 5 years ahead. Example:
                ``2027-10-16T18:30:00Z``
            ends_at: ISO 8601, UTC only. Must be after ``starts_at``.
            url: **Required.** The http(s) address of your own booking page. Members tap through to it to book; Agilis
                does not sell tickets. An event cannot be published without one.
            environment: ``TEST`` or ``LIVE``. Must be your API key's own mode (HTTP 403 otherwise). Decides whether
                ``balance_after`` subtracts the fee; ``balance`` is the balance for that mode.
            advertised_name: The business name members see as “Listed by …” instead of your trading name. Up to 100
                characters; must not start with http://, https:// or www.; no HTML or line breaks. Omit or send empty to
                show your trading name. You must be authorised by the business you name.
            price_min: Ticket price, shown to members. Omit both to show no price (such events sort after priced ones
                when members sort by price). Send ``0`` for both to mark the event as free. Send the same value twice
                for a single price.
            price_max: Ticket price, shown to members. Omit both to show no price (such events sort after priced ones
                when members sort by price). Send ``0`` for both to mark the event as free. Send the same value twice
                for a single price.
            currency: Currency of the ticket price, one of https://www.agilis.dating/api-doc#eventCurrenciesSectionid.
                Required whenever a price is supplied. It describes the ticket price only and has no effect on what you
                are charged.
            image: JPG or PNG, detected from the file's content (not its name), up to **10 MB**, at least **1280 × 720**
                pixels. Members see events at 16:9: the image is scaled to fill a 16:9 frame with its centre kept and
                the overflow trimmed (a *centred cover crop*), never stretched or letterboxed. Pass ``crop[x]``,
                ``crop[y]``, ``crop[w]`` to choose the area yourself. If the area would be below 1280 × 720 the image is
                rejected rather than enlarged. Every image is decoded and re-encoded (so only a fresh copy is stored,
                with EXIF data including GPS removed), content-moderated, and scanned. Use ``POST /events/preview`` to
                see the result before paying.
            crop_x: With ``image``: the top-left corner and width, in pixels of the uploaded image, of the 16:9 area to
                use. The height is derived. Minimum width 1280. Omit for the centred cover crop.
            crop_y: With ``image``: the top-left corner and width, in pixels of the uploaded image, of the 16:9 area to
                use. The height is derived. Minimum width 1280. Omit for the centred cover crop.
            crop_w: With ``image``: the top-left corner and width, in pixels of the uploaded image, of the 16:9 area to
                use. The height is derived. Minimum width 1280. Omit for the centred cover crop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/events/preview"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=multipart_body(
                param[str]("title", title),
                param[str]("description", description),
                param[str]("venue_name", venue_name),
                param[str]("address", address),
                param[str]("city", city),
                param[str]("country_code", country_code),
                param[list[float]]("location", location),
                param[RFC3339DateTime]("starts_at", starts_at),
                param[RFC3339DateTime]("ends_at", ends_at),
                param[str]("url", url),
                param[EnvironmentModelOrStr]("environment", environment),
                param[str | None]("advertised_name", advertised_name),
                param[float | None]("price_min", price_min),
                param[float | None]("price_max", price_max),
                param[str | None]("currency", currency),
                file_part("image", image) if image is not None else None,
                param[int | None]("crop[x]", crop_x),
                param[int | None]("crop[y]", crop_y),
                param[int | None]("crop[w]", crop_w),
            ),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[EventsPreviewResponse],
            error_mapper=preview_event_error_mapper,
            request_options=request_options,
        )

    async def publish_event(
        self,
        idempotency_key: str,
        title: str,
        description: str,
        venue_name: str,
        address: str,
        city: str,
        country_code: str,
        location: list[float],
        starts_at: RFC3339DateTime,
        ends_at: RFC3339DateTime,
        url: str,
        payment_method: PaymentMethodOrStr,
        environment: EnvironmentPublishEventOrStr,
        *,
        dry_run: bool | None = None,
        advertised_name: str | None = None,
        price_min: float | None = None,
        price_max: float | None = None,
        currency: str | None = None,
        image: AsyncFileInput | None = None,
        preview_token: str | None = None,
        source_event_id: int | None = None,
        crop_x: int | None = None,
        crop_y: int | None = None,
        crop_w: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EventsResponse, PublishEventErrorBody]:
        """Publishes one dated event. Sent as ``multipart/form-data``. Publishing costs one flat price, deducted from
        your balance: **£10, converted into your organisation's billing currency at the day's European Central Bank
        reference rate**. The charge and the event are created together: if your balance is too low, nothing is created
        and nothing is charged. Listings are **non-refundable** once published, including if you later cancel. A
        recurring class is one event per date. **There is no ``category_id``:** the category is determined from your
        title, description and venue name and returned in the response — preview it first if you want to see it before
        paying.

        Args:
            idempotency_key: A unique value per event, for example a UUID. Retrying with the same key and the same
                fields returns the original response and never charges twice.
            title: Up to 120 characters.
            description: Up to 5,000 characters.
            venue_name: Example: ``Bar Salsa``. Read, with the title and description, to determine the category.
            address: Street address of the venue.
            city: Example: ``London``
            country_code: ISO 3166-1 alpha-2. Example: ``GB`` (not UK).
            location: Latitude first, then longitude, of the venue. Example: ``51.5133``, ``-0.1300``. **Coordinates are
                required and an address is not a substitute.** Every member sees how far the venue is from them, and
                that distance orders the list and drives the radius filter. ``address`` and ``city`` are shown to
                members but are never converted to coordinates on our side.
            starts_at: ISO 8601, UTC only. Must be in the future and no more than 5 years ahead. Example:
                ``2027-10-16T18:30:00Z``
            ends_at: ISO 8601, UTC only. Must be after ``starts_at``.
            url: **Required.** The http(s) address of your own booking page. Members tap through to it to book; Agilis
                does not sell tickets. An event cannot be published without one.
            payment_method: ``B`` — pay from your balance. Payment by Stripe link is not available for events.
            environment: ``TEST`` or ``LIVE``. Must be your API key's own mode: a ``pk_live_`` key publishes LIVE events
                only, a ``pk_test_`` key TEST events only (HTTP 403 otherwise). A TEST event is validated, classified
                and moderated in full, including the balance check against your TEST balance, but is never charged,
                never invoiced and never shown to members.
            dry_run: Optional. ``true`` runs every check a real publish makes (the fields, LIVE availability, the Terms,
                the fee, the category, the image and its moderation, your balance and any spending limit) and gives the
                same answer, or the same refusal, that the publish would. On success it gives ``listing_fee``,
                ``amount_to_charge``, ``category``, and ``balance`` and ``balance_after`` (your own balance before and
                after), marked ``dry_run: true``. Nothing is created, stored or charged, and no ``Idempotency-Key`` is
                needed.
            advertised_name: The business name members see as “Listed by …” instead of your trading name. Up to 100
                characters; must not start with http://, https:// or www.; no HTML or line breaks. Omit or send empty to
                show your trading name. You must be authorised by the business you name.
            price_min: Ticket price, shown to members. Omit both to show no price (such events sort after priced ones
                when members sort by price). Send ``0`` for both to mark the event as free. Send the same value twice
                for a single price.
            price_max: Ticket price, shown to members. Omit both to show no price (such events sort after priced ones
                when members sort by price). Send ``0`` for both to mark the event as free. Send the same value twice
                for a single price.
            currency: Currency of the ticket price, one of https://www.agilis.dating/api-doc#eventCurrenciesSectionid.
                Required whenever a price is supplied. It describes the ticket price only and has no effect on what you
                are charged.
            image: JPG or PNG, detected from the file's content (not its name), up to **10 MB**, at least **1280 × 720**
                pixels. Members see events at 16:9: the image is scaled to fill a 16:9 frame with its centre kept and
                the overflow trimmed (a *centred cover crop*), never stretched or letterboxed. Pass ``crop[x]``,
                ``crop[y]``, ``crop[w]`` to choose the area yourself. If the area would be below 1280 × 720 the image is
                rejected rather than enlarged. Every image is decoded and re-encoded (so only a fresh copy is stored,
                with EXIF data including GPS removed), content-moderated, and scanned. Use ``POST /events/preview`` to
                see the result before paying.
            preview_token: From ``POST /events/preview``. Publishes exactly the image you previewed, with the crop you
                saw. Single-use.
            source_event_id: Reuse the image of one of your organisation's existing events, for example last week's
                class. The image is copied to the new event (not shared). Send ``crop[]`` on a later ``PATCH`` to
                re-frame it.
            crop_x: With ``image`` only: the 16:9 area to use. See Preview Event.
            crop_y: With ``image`` only: the 16:9 area to use. See Preview Event.
            crop_w: With ``image`` only: the 16:9 area to use. See Preview Event.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/events"),
            query_params=[param[bool | None]("dry_run", dry_run)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=multipart_body(
                param[str]("title", title),
                param[str]("description", description),
                param[str]("venue_name", venue_name),
                param[str]("address", address),
                param[str]("city", city),
                param[str]("country_code", country_code),
                param[list[float]]("location", location),
                param[RFC3339DateTime]("starts_at", starts_at),
                param[RFC3339DateTime]("ends_at", ends_at),
                param[str]("url", url),
                param[PaymentMethodOrStr]("payment_method", payment_method),
                param[EnvironmentPublishEventOrStr]("environment", environment),
                param[str | None]("advertised_name", advertised_name),
                param[float | None]("price_min", price_min),
                param[float | None]("price_max", price_max),
                param[str | None]("currency", currency),
                file_part("image", image) if image is not None else None,
                param[str | None]("preview_token", preview_token),
                param[int | None]("source_event_id", source_event_id),
                param[int | None]("crop[x]", crop_x),
                param[int | None]("crop[y]", crop_y),
                param[int | None]("crop[w]", crop_w),
            ),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[EventsResponse],
            error_mapper=publish_event_error_mapper,
            request_options=request_options,
        )

    async def reschedule_event(
        self,
        event_id: int,
        body: EventsRescheduleRequest | EventsRescheduleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EventsRescheduleResponse, RescheduleEventErrorBody]:
        """Moves a published event to a new date, at no charge. Within a few minutes the app shows the new date, and
        anyone who had accepted an invitation to the event is asked to confirm again, because nobody has agreed to the
        new date yet. **You are responsible for informing everyone who booked through your own booking system** of the
        change and the reason for it; Agilis may notify its members but does not guarantee it, and is not responsible
        for communication about your event. Use this rather than cancelling and publishing again.

        Args:
            event_id: Path parameter. Example: ``3104``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/events/{event_id}/reschedule"),
            path_params=[param[int]("event_id", event_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventsRescheduleRequest | EventsRescheduleRequestDict](body),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[EventsRescheduleResponse],
            error_mapper=reschedule_event_error_mapper,
            request_options=request_options,
        )
