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
from ..errors.add_test_funds_error import AddTestFundsErrorBody, add_test_funds_error_mapper
from ..errors.create_offer_error import CreateOfferErrorBody, create_offer_error_mapper
from ..errors.delete_offer_error import DeleteOfferErrorBody, delete_offer_error_mapper
from ..errors.estimate_offer_price_error import EstimateOfferPriceErrorBody, estimate_offer_price_error_mapper
from ..errors.get_offer_analytics_error import GetOfferAnalyticsErrorBody, get_offer_analytics_error_mapper
from ..errors.get_offer_error import GetOfferErrorBody, get_offer_error_mapper
from ..errors.list_categories_error import ListCategoriesErrorBody, list_categories_error_mapper
from ..errors.list_interests_error import ListInterestsErrorBody, list_interests_error_mapper
from ..errors.list_offers_error import ListOffersErrorBody, list_offers_error_mapper
from ..errors.pause_offer_error import PauseOfferErrorBody, pause_offer_error_mapper
from ..errors.resume_offer_error import ResumeOfferErrorBody, resume_offer_error_mapper
from ..models.balance_test_funds_response import BalanceTestFundsResponse
from ..models.categories_response import CategoriesResponse
from ..models.enums.button_preset import ButtonPresetOrStr
from ..models.enums.environment_create_offer import EnvironmentCreateOfferOrStr
from ..models.enums.environment_list_offers import EnvironmentListOffersOrStr
from ..models.enums.gender_all import GenderAllOrStr
from ..models.enums.interval import IntervalOrStr
from ..models.enums.offer_status import OfferStatusOrStr
from ..models.enums.payment_method_agilis_advertising_rest_api_offers import (
    PaymentMethodAgilisAdvertisingRestApiOffersOrStr,
)
from ..models.interests_response import InterestsResponse
from ..models.offer import Offer
from ..models.offer_analytics import OfferAnalytics
from ..models.offers_pause_response import OffersPauseResponse
from ..models.offers_price_estimate_request import OffersPriceEstimateRequest, OffersPriceEstimateRequestDict
from ..models.offers_price_estimate_response import OffersPriceEstimateResponse
from ..models.offers_response import OffersResponse
from ..models.offers_response_delete_offer import OffersResponseDeleteOffer
from ..models.offers_response_list_offers import OffersResponseListOffers
from ..models.offers_resume_response import OffersResumeResponse
from ..server.server import Server


class Offers:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OffersWithRawResponse(client, server, auth)

    def add_test_funds(self, *, request_options: RequestOptionsOrDict | None = None) -> BalanceTestFundsResponse:
        """**TEST keys only.** Adds free test funds to your own TEST balance (the API key owner's) and to your
        organisation's, so you can create TEST offers and publish TEST events without a card. Nothing is charged, no
        invoice is raised, and a LIVE balance never changes. There is no request body and no limit on how often you call
        it.

        **A fixed amount in your billing currency**, the same every time and never converted: GBP, EUR, USD and CHF
        **100**; CAD, AUD and NZD **200**; PLN and AED **500**; DKK, NOK and SEK **1,000**; MXN **2,000**. Any other
        billing currency: **100**.

        A LIVE key is refused with HTTP 403 and nothing changes: LIVE balances are topped up in the Ad Portal. The
        addition is sent as a ``balance.topped_up`` webhook event in TEST mode, and is listed on the Ad Portal's API
        activity page.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Test funds added to your TEST balance. Nothing was charged.

        Raises:
            ApiError: Authentication failure. E1: The key is a LIVE key: nothing changes. Message: "Test funds can only
                be added with a Test key. Live balances are topped up in the Ad Portal." Rate limit exceeded (60
                requests a minute per API key, or repeated invalid keys): wait for the number of seconds in Retry-After.
                Internal server error. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(self._with_raw_response.add_test_funds(request_options=request_options))

    def create_offer(
        self,
        idempotency_key: str,
        category_id: int,
        title: str,
        description: str,
        push_notification_title: str,
        push_notification_message: str,
        url: str,
        image: FileInput,
        location: list[float],
        radius: int,
        start_datetime: RFC3339DateTime,
        expiry_datetime: RFC3339DateTime,
        payment_method: PaymentMethodAgilisAdvertisingRestApiOffersOrStr,
        environment: EnvironmentCreateOfferOrStr,
        *,
        dry_run: bool | None = None,
        terms_and_conditions: str | None = None,
        advertised_name: str | None = None,
        button_preset: ButtonPresetOrStr | None = None,
        button_text: str | None = None,
        gender: list[GenderAllOrStr] | None = None,
        interests: list[int] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> OffersResponse:
        """Creates a new offer for the authenticated advertiser. The request is sent as ``multipart/form-data`` with the
        offer image supplied as a binary file stream. The image is checked by automated content moderation before the
        offer is created: if it fails, nothing is created and nothing is charged.

        **Paying by Stripe link** (``payment_method=E``): the offer is created in **Awaiting Payment** and the response
        carries a ``payment_url``. Stripe's ``checkout.session.completed`` webhook activates it: **Active** if its start
        has passed, **Scheduled** if not. An organisation registered in the UK pays VAT at 20% on top, as a separate
        line on the Stripe page. Stripe will not take a card payment below its minimum for the currency (for example
        £0.30, US$0.50 or €0.50): such an offer is refused with ``E1``.

        **Paying from balance** (``payment_method=B``): the offer's price is deducted at once, from the balance of the
        offer's own mode (TEST and LIVE balances are separate). Compare your balance with ``estimated_cost`` from the
        price estimate, never ``price_estimate``.

        There is no ``currency`` parameter: every offer is priced and charged in your organisation's billing currency,
        named in the response.

        Args:
            idempotency_key: A unique value you generate per offer (for example a UUID v4). Replaying the same key
                safely retries the request without creating a duplicate offer or a second Stripe payment; the original
                response, including any ``payment_url``, is returned verbatim. Missing: HTTP 400 / ``E1``.
            category_id: A valid category ID from the Category List API. Example: ``1``
            title: Up to 40 characters. Example: ``"20% off summer sale"``
            description: Up to 500 characters. Example: ``"Discount valid through July"``
            push_notification_title: The title of the notification sent to members who chose to get offer notifications,
                shown on their lock screen as you write it (it is not translated). 5 to 50 characters. Missing: ``E10``;
                too short: ``E11``; too long: ``E12``; refused by content moderation: ``E13``. Example: ``"20% off this
                summer"``
            push_notification_message: The notification's message, under the title. 5 to 150 characters; phones cut it
                at about 100, so keep it short. Same return codes as ``push_notification_title``. Example: ``"Show this
                at the till for 20% off everything until the end of July."``
            url: Your offer page. Example: ``"https://advertiseroffer.com"``
            image: JPG, PNG or GIF, maximum 5 MB, sent as a binary file stream. Recommended size: ``1080x1080px``
            location: Latitude and longitude as two values. Example: ``[51.5074, -0.1278]``
            radius: Radius in miles, minimum 5, maximum 30. Example: ``10``
            start_datetime: ISO 8601, UTC. Now or later: a start more than 60 seconds before now (UTC) is refused with
                ``E1``. Example: ``"2027-07-10T08:00:00Z"``
            expiry_datetime: ISO 8601, UTC; at least 60 seconds after ``start_datetime``. Example:
                ``"2027-07-12T20:30:00Z"``
            payment_method: ``E`` = Stripe payment link by email; ``B`` = deduct from your own balance: the balance of
                the person who owns the API key, in the offer's mode (TEST and LIVE balances are separate). The
                Organisation balance in the Ad Portal is everyone's balances added together, not a shared wallet. For
                ``E``, an organisation registered in the UK is charged VAT at 20% on top, as a separate line on the
                Stripe payment page. The offer's price and balance stay net of VAT.
            environment: ``TEST`` or ``LIVE``, in capitals. Must be your API key's own mode: a ``pk_live_`` key creates
                LIVE offers only, a ``pk_test_`` key TEST offers only.
            dry_run: Optional. ``true`` runs every check a real create makes, image moderation included, and gives the
                same answer, or the same refusal, that the create would. On success it says what the offer would cost
                and how it would be paid (``price``, ``matching_members``, and ``balance`` and ``balance_after``, your
                own balance before and after, or ``card_amount``), marked ``dry_run: true``. Nothing is created, stored
                or charged, and no ``Idempotency-Key`` is needed.
            terms_and_conditions: Up to 500 characters. Example: ``"Valid online only."``
            advertised_name: The business name members see on the offer instead of your organisation's trading name —
                for example when an agency advertises for a client. Up to 100 characters; must not start with http://,
                https:// or www.; no HTML or line breaks. Omit or send empty to show your trading name. You must be
                authorised by the business you name. Invoices and analytics stay in your organisation's name. Example:
                ``"Brighton Bakehouse"``
            button_preset: The words on the offer's button in the Agilis apps and web app: ``claim_offer`` (Claim Offer,
                the default when omitted or empty), ``visit_website`` (Visit our website), ``install_app`` (Install our
                app), ``book_now`` (Book now), ``get_directions`` (Get directions) or ``custom`` (your own words, in
                ``button_text``). Ready-made texts are shown in each member's app language. Whatever the text, the
                button opens your ``url``. Any other value: ``E14``. Example: ``"book_now"``
            button_text: Your own button text: required when ``button_preset`` is ``custom``, ignored otherwise. Plain
                text on one line, 1 to 20 characters after trimming, shown exactly as you write it in every language (it
                is not translated). Missing, empty, with a line break or with HTML: ``E15``; over 20 characters:
                ``E16``. Example: ``"Show this at the bar"``
            gender: Target specific genders. One or more of ``Male``, ``Female``, ``Non-binary``, ``All``. Omitting the
                field, or including ``All``, reaches every gender. Narrowing this reduces the audience and therefore the
                price. Example: ``["Male", "Female"]``
            interests: Target users by interest, using ids from ``GET /interests``. A user matches if they share **any**
                of the interests supplied. Omitting the field applies no interest filter. Narrowing this reduces the
                audience and therefore the price. Example: ``[3, 7]``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Offer created: payment link issued (``E``), or Active/Scheduled if paid from balance (``B``). E2: The
                image failed automated content moderation: nothing created. Choose a different image. E3: Your balance
                (the API key owner's, in the offer's mode) is less than the offer's cost (``payment_method=B`` only).
                LIVE: top up in the Ad Portal and retry. TEST: add free test funds with `POST /balance/test-funds
                <https://www.agilis.dating/api-doc#testFundsSection>`__ (MCP: ``add_test_funds``; no card, nothing
                charged) and retry. LIVE message: "Your balance is insufficient. Please top up and try again." TEST
                message: "Your Test balance is insufficient. Add free test funds with POST /balance/test-funds (MCP:
                add_test_funds) or in the Ad Portal under Balance, then try again." (see `Add Test Funds
                <https://www.agilis.dating/api-doc#testFundsSection>`__). E17: LIVE only: this would go over one of your
                organisation's spending limits (for one listing, a day or a month, the organisation's or the API key
                owner's own). Nothing was created or charged. ``limit`` gives ``applies_to`` (``organisation`` or
                ``person``), ``period`` (``listing``, ``day`` or ``month``), ``amount``, ``spent``, ``price``,
                ``currency``, ``resets_at`` (UTC, ``null`` for one listing) and ``time_zone``. An Org Admin sets limits
                in the Ad Portal under Settings. A dry run returns the same.

        Raises:
            ApiError: E1: One or more inputs are missing or invalid: an invalid datetime, a duration under 60 seconds, a
                radius outside 5 to 30 miles, an oversized image or wrong file type, an unrecognised ``gender`` value,
                an unknown ``interests`` id, or an ``advertised_name`` over 100 characters, starting with http://,
                https:// or www., or containing HTML or a line break. E1: ``start_datetime`` is more than 60 seconds
                before now (UTC): nothing created or charged. Message: "start_datetime cannot be in the past. Use the
                current time or later." E1: A card payment (``payment_method=E``) below Stripe's minimum for your
                currency: nothing created; the message names the minimum. E1: The ``Idempotency-Key`` header is missing.
                Message: "Idempotency-Key header is required." E4: Offer quota limit exceeded: the user or organisation
                has reached its maximum number of offers. E5: No Agilis users match the targeting supplied: nothing
                created. Widen the radius or broaden the ``gender`` or ``interests`` targeting. E6: Your billing
                currency cannot be billed right now: nothing created or charged. The message is either ``Your
                organisation's currency (XYZ) is not one Agilis bills in. An Org Admin can choose a supported billing
                currency in the Ad Portal. You have not been charged.`` or ``Prices in XYZ are temporarily unavailable
                because the exchange rate is out of date. Please try again later. You have not been charged.``, with
                your currency code in place of XYZ. E10: ``push_notification_title`` or ``push_notification_message`` is
                missing or empty: nothing created or charged. The message names the field, for example
                "push_notification_title is required." E11: ``push_notification_title`` or ``push_notification_message``
                is shorter than 5 characters: nothing created or charged. The message names the field. E12:
                ``push_notification_title`` is over 50 characters, or ``push_notification_message`` over 150: nothing
                created or charged. The message names the field and its limit. E13: The notification text failed
                automated content moderation: nothing created or charged. The message names the field, for example
                "push_notification_message can't be used in a notification. Please change it." E14: ``button_preset`` is
                not one of ``claim_offer``, ``visit_website``, ``install_app``, ``book_now``, ``get_directions`` or
                ``custom``: nothing created or charged. E15: ``button_preset`` is ``custom`` and ``button_text`` is
                missing, empty, or contains a line break or HTML: nothing created or charged. Message: "button_text is
                required when button_preset is custom, as plain text on one line." E16: ``button_text`` is over 20
                characters: nothing created or charged. Message: "button_text must be 20 characters or fewer."
                Authentication failure. E1: ``environment`` is not your API key's mode: nothing created or charged. Use
                a key created in that mode. E9: Your organisation has not accepted the current Agilis Advertising Terms
                and Conditions: nothing created or charged. An Org Admin must accept them in the Ad Portal
                (`adportal.agilis.dating <https://adportal.agilis.dating>`__); then retry with the same
                ``Idempotency-Key``. The ``Idempotency-Key`` was reused while the first request is still being
                processed: retry shortly. The ``Idempotency-Key`` was reused with a different payload. Rate limit
                exceeded (60 requests a minute per API key, or repeated invalid keys): wait for the number of seconds in
                Retry-After. Internal server error. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            self._with_raw_response.create_offer(
                idempotency_key,
                category_id,
                title,
                description,
                push_notification_title,
                push_notification_message,
                url,
                image,
                location,
                radius,
                start_datetime,
                expiry_datetime,
                payment_method,
                environment,
                dry_run=dry_run,
                terms_and_conditions=terms_and_conditions,
                advertised_name=advertised_name,
                button_preset=button_preset,
                button_text=button_text,
                gender=gender,
                interests=interests,
                request_options=request_options,
            ),
        )

    def delete_offer(
        self, offer_id: int, *, dry_run: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> OffersResponseDeleteOffer:
        """Deletes an offer belonging to the authenticated account, in your API key's mode (an offer of the other mode
        is not found).

        **Awaiting Payment:** the offer's Stripe payment page is closed first, so it can no longer be paid. If Stripe
        reports that the payment has just been completed, or the page cannot be closed, nothing is deleted (``E6``,
        ``E7`` below).

        **Paid offers** (Active, Scheduled or Paused): the offer's Unused Time is credited to your balance in the
        offer's own mode. Unused Time is the part of the scheduled period in which the offer did not run: the time from
        the deletion to the scheduled end, plus any time it spent paused. An offer deleted before it starts is credited
        in full. The credit is net of VAT and goes to your balance, never back to a card.

        Args:
            offer_id: Path parameter. Example: ``45``
            dry_run: Optional. ``true`` answers with what deleting would do, including the Unused Time ``refund`` it
                would credit, marked ``dry_run: true``. Nothing is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Offer deleted successfully.

        Raises:
            ApiError: E1: Invalid input, or "Offer not found": the offer does not belong to this account or is in the
                other mode. E6: The payment for this offer has just been completed, so it is no longer awaiting payment.
                Nothing has been deleted. Retrieve the offer again; if you still delete it, its Unused Time is credited
                to your balance. Rate limit exceeded (60 requests a minute per API key, or repeated invalid keys): wait
                for the number of seconds in Retry-After. E7: The payment page could not be closed. Nothing has been
                deleted. Try again in a few minutes. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(self._with_raw_response.delete_offer(offer_id, dry_run=dry_run, request_options=request_options))

    def estimate_offer_price(
        self,
        body: OffersPriceEstimateRequest | OffersPriceEstimateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> OffersPriceEstimateResponse:
        """Calculates what an offer will cost before it is created: its size in Ad Units (duration in hours × the number
        of Agilis users it would reach) and what those units cost in money. Only active, non-banned accounts are
        counted. Pass the same ``gender`` and ``interests`` values you intend to create the offer with, otherwise the
        estimate will be higher than the amount actually charged.

        ``price_estimate`` is a number of **Ad Units**, not money. ``estimated_cost`` is the **money** the offer will
        cost, and is the figure to compare with your balance.

        There is no ``currency`` parameter: the estimate is always in your organisation's billing currency, named in the
        response's ``currency`` field.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Estimate calculated successfully.

        Raises:
            ApiError: E1: One or more inputs are missing or invalid, or ``start_datetime`` is in the past (more than 60
                seconds before now). E2: A date/time is not in valid ISO 8601 format. Authentication failure. E1:
                ``environment`` is not your API key's mode. Rate limit exceeded (60 requests a minute per API key, or
                repeated invalid keys): wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode |
                RawError``."""
        return unwrap(self._with_raw_response.estimate_offer_price(body, request_options=request_options))

    def get_offer(self, offer_id: int, *, request_options: RequestOptionsOrDict | None = None) -> Offer:
        """Returns one offer, with the same fields as an item of ``GET /offers``, in your API key's mode. An Org Admin's
        key can read any offer in the organisation; other keys read their own offers. Read only: offers cannot be
        edited.

        Args:
            offer_id: Path parameter. Example: ``45``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Offer returned.

        Raises:
            ApiError: Invalid API key or disabled account. E1: "Offer not found": no such offer, or it belongs to
                another account, is in the other mode, or was deleted. Rate limit exceeded (60 requests a minute per API
                key, or repeated invalid keys): wait for the number of seconds in Retry-After. Internal server error.
                ``error`` is ``ReturnCode | RawError``."""
        return unwrap(self._with_raw_response.get_offer(offer_id, request_options=request_options))

    def get_offer_analytics(
        self, offer_id: int, interval: IntervalOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> OfferAnalytics:
        """Returns view and click metrics for a specific offer over the requested time interval: the totals, the same
        figures for each day, and who responded by age group and gender. The offer must belong to the account that owns
        the API key and be in the key's mode. These are the figures the Ad Portal's Analytics page shows. Agilis does
        not know whether a click led to a sale, a booking or a visit.

        Args:
            offer_id: Path parameter. Example: ``45``
            interval: One of ``24h``, ``7d``, ``30d``, ``60d``, ``90d`` or ``all``. The period runs back from now:
                ``7d`` is the last 7 × 24 hours.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Analytics returned successfully.

        Raises:
            ApiError: Missing or invalid ``interval``. Invalid API key, disabled account, or the offer does not belong
                to this account or is in the other mode. Rate limit exceeded (60 requests a minute per API key, or
                repeated invalid keys): wait for the number of seconds in Retry-After. Internal server error. ``error``
                is ``ReturnCode | RawError``."""
        return unwrap(self._with_raw_response.get_offer_analytics(offer_id, interval, request_options=request_options))

    def list_categories(self, *, request_options: RequestOptionsOrDict | None = None) -> CategoriesResponse:
        """Returns all active categories available to the organisation that owns the API key. It is typically called
        before creating an offer, because offer creation requires a valid category ID returned by this endpoint.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Categories retrieved successfully.

        Raises:
            ApiError: Invalid API key or disabled account. Rate limit exceeded (60 requests a minute per API key, or
                repeated invalid keys): wait for the number of seconds in Retry-After. Internal server error. ``error``
                is ``ReturnCode | RawError``."""
        return unwrap(self._with_raw_response.list_categories(request_options=request_options))

    def list_interests(self, *, request_options: RequestOptionsOrDict | None = None) -> InterestsResponse:
        """Returns the interests available for offer targeting. Call it before creating an offer if you intend to use
        the optional ``interests`` array, which restricts the offer to users who have selected at least one of the
        interests supplied.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Interests retrieved successfully.

        Raises:
            ApiError: Invalid API key or disabled account. Rate limit exceeded (60 requests a minute per API key, or
                repeated invalid keys): wait for the number of seconds in Retry-After. Internal server error. ``error``
                is ``ReturnCode | RawError``."""
        return unwrap(self._with_raw_response.list_interests(request_options=request_options))

    def list_offers(
        self,
        environment: EnvironmentListOffersOrStr,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        offer_status: OfferStatusOrStr | None = None,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> OffersResponseListOffers:
        """Returns a **paginated** list of offers created by the authenticated advertiser for the requested environment,
        newest first. Offers whose image was rejected by content moderation are never created, so they are not returned,
        and deleted offers are excluded. Page through results with ``limit`` and ``cursor``.

        Args:
            environment: ``test`` or ``live`` (case-insensitive). Must be your API key's own mode. Example:
                ``/offers?environment=test``
            limit: Page size. Default ``20``, maximum ``100``.
            cursor: Opaque token from the previous page's ``next_cursor``. Omit for the first page.
            offer_status: Lifecycle filter: ``awaiting_payment``, ``active``, ``paused`` or ``ended``
                (case-insensitive).
            created_after: ISO 8601, UTC. Offers created at or after this time.
            created_before: ISO 8601, UTC. Offers created at or before this time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page returned (empty ``data`` array if none match).

        Raises:
            ApiError: Invalid query parameter (``limit``, ``cursor``, ``offer_status`` or date). Invalid API key or
                disabled account. ``environment`` is not your API key's mode. Rate limit exceeded (60 requests a minute
                per API key, or repeated invalid keys): wait for the number of seconds in Retry-After. Internal server
                error. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            self._with_raw_response.list_offers(
                environment,
                limit=limit,
                cursor=cursor,
                offer_status=offer_status,
                created_after=created_after,
                created_before=created_before,
                request_options=request_options,
            ),
        )

    def pause_offer(self, offer_id: int, *, request_options: RequestOptionsOrDict | None = None) -> OffersPauseResponse:
        """Pauses a running offer. The offer must belong to the account that owns the API key and be in the key's mode
        (TEST or LIVE). Any other offer returns HTTP 401 with ``E1``. Time spent paused is Unused Time: it is credited
        to your balance if you later delete the offer.

        Args:
            offer_id: Path parameter. Example: ``45``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Offer paused successfully. E2: Offer has already ended. E3: Offer is already paused. E5: Offer is
                awaiting payment.

        Raises:
            ApiError: E1: Invalid API key, disabled account, or the offer does not belong to this account or is in the
                other mode. Rate limit exceeded (60 requests a minute per API key, or repeated invalid keys): wait for
                the number of seconds in Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(self._with_raw_response.pause_offer(offer_id, request_options=request_options))

    def resume_offer(
        self, offer_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> OffersResumeResponse:
        """Resumes a paused offer. The offer must belong to the account that owns the API key and be in the key's mode.
        Any other offer returns HTTP 401 with ``E1``.

        Args:
            offer_id: Path parameter. Example: ``45``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S2: Offer resumed successfully. E2: Offer has already ended. E4: Offer is already running. E5: Offer is
                awaiting payment.

        Raises:
            ApiError: E1: Invalid API key, disabled account, or the offer does not belong to this account or is in the
                other mode. Rate limit exceeded (60 requests a minute per API key, or repeated invalid keys): wait for
                the number of seconds in Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(self._with_raw_response.resume_offer(offer_id, request_options=request_options))

    @property
    def with_raw_response(self) -> OffersWithRawResponse:
        return self._with_raw_response


class AsyncOffers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOffersWithRawResponse(client, server, auth)

    async def add_test_funds(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> BalanceTestFundsResponse:
        """**TEST keys only.** Adds free test funds to your own TEST balance (the API key owner's) and to your
        organisation's, so you can create TEST offers and publish TEST events without a card. Nothing is charged, no
        invoice is raised, and a LIVE balance never changes. There is no request body and no limit on how often you call
        it.

        **A fixed amount in your billing currency**, the same every time and never converted: GBP, EUR, USD and CHF
        **100**; CAD, AUD and NZD **200**; PLN and AED **500**; DKK, NOK and SEK **1,000**; MXN **2,000**. Any other
        billing currency: **100**.

        A LIVE key is refused with HTTP 403 and nothing changes: LIVE balances are topped up in the Ad Portal. The
        addition is sent as a ``balance.topped_up`` webhook event in TEST mode, and is listed on the Ad Portal's API
        activity page.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Test funds added to your TEST balance. Nothing was charged.

        Raises:
            ApiError: Authentication failure. E1: The key is a LIVE key: nothing changes. Message: "Test funds can only
                be added with a Test key. Live balances are topped up in the Ad Portal." Rate limit exceeded (60
                requests a minute per API key, or repeated invalid keys): wait for the number of seconds in Retry-After.
                Internal server error. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(await self._with_raw_response.add_test_funds(request_options=request_options))

    async def create_offer(
        self,
        idempotency_key: str,
        category_id: int,
        title: str,
        description: str,
        push_notification_title: str,
        push_notification_message: str,
        url: str,
        image: AsyncFileInput,
        location: list[float],
        radius: int,
        start_datetime: RFC3339DateTime,
        expiry_datetime: RFC3339DateTime,
        payment_method: PaymentMethodAgilisAdvertisingRestApiOffersOrStr,
        environment: EnvironmentCreateOfferOrStr,
        *,
        dry_run: bool | None = None,
        terms_and_conditions: str | None = None,
        advertised_name: str | None = None,
        button_preset: ButtonPresetOrStr | None = None,
        button_text: str | None = None,
        gender: list[GenderAllOrStr] | None = None,
        interests: list[int] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> OffersResponse:
        """Creates a new offer for the authenticated advertiser. The request is sent as ``multipart/form-data`` with the
        offer image supplied as a binary file stream. The image is checked by automated content moderation before the
        offer is created: if it fails, nothing is created and nothing is charged.

        **Paying by Stripe link** (``payment_method=E``): the offer is created in **Awaiting Payment** and the response
        carries a ``payment_url``. Stripe's ``checkout.session.completed`` webhook activates it: **Active** if its start
        has passed, **Scheduled** if not. An organisation registered in the UK pays VAT at 20% on top, as a separate
        line on the Stripe page. Stripe will not take a card payment below its minimum for the currency (for example
        £0.30, US$0.50 or €0.50): such an offer is refused with ``E1``.

        **Paying from balance** (``payment_method=B``): the offer's price is deducted at once, from the balance of the
        offer's own mode (TEST and LIVE balances are separate). Compare your balance with ``estimated_cost`` from the
        price estimate, never ``price_estimate``.

        There is no ``currency`` parameter: every offer is priced and charged in your organisation's billing currency,
        named in the response.

        Args:
            idempotency_key: A unique value you generate per offer (for example a UUID v4). Replaying the same key
                safely retries the request without creating a duplicate offer or a second Stripe payment; the original
                response, including any ``payment_url``, is returned verbatim. Missing: HTTP 400 / ``E1``.
            category_id: A valid category ID from the Category List API. Example: ``1``
            title: Up to 40 characters. Example: ``"20% off summer sale"``
            description: Up to 500 characters. Example: ``"Discount valid through July"``
            push_notification_title: The title of the notification sent to members who chose to get offer notifications,
                shown on their lock screen as you write it (it is not translated). 5 to 50 characters. Missing: ``E10``;
                too short: ``E11``; too long: ``E12``; refused by content moderation: ``E13``. Example: ``"20% off this
                summer"``
            push_notification_message: The notification's message, under the title. 5 to 150 characters; phones cut it
                at about 100, so keep it short. Same return codes as ``push_notification_title``. Example: ``"Show this
                at the till for 20% off everything until the end of July."``
            url: Your offer page. Example: ``"https://advertiseroffer.com"``
            image: JPG, PNG or GIF, maximum 5 MB, sent as a binary file stream. Recommended size: ``1080x1080px``
            location: Latitude and longitude as two values. Example: ``[51.5074, -0.1278]``
            radius: Radius in miles, minimum 5, maximum 30. Example: ``10``
            start_datetime: ISO 8601, UTC. Now or later: a start more than 60 seconds before now (UTC) is refused with
                ``E1``. Example: ``"2027-07-10T08:00:00Z"``
            expiry_datetime: ISO 8601, UTC; at least 60 seconds after ``start_datetime``. Example:
                ``"2027-07-12T20:30:00Z"``
            payment_method: ``E`` = Stripe payment link by email; ``B`` = deduct from your own balance: the balance of
                the person who owns the API key, in the offer's mode (TEST and LIVE balances are separate). The
                Organisation balance in the Ad Portal is everyone's balances added together, not a shared wallet. For
                ``E``, an organisation registered in the UK is charged VAT at 20% on top, as a separate line on the
                Stripe payment page. The offer's price and balance stay net of VAT.
            environment: ``TEST`` or ``LIVE``, in capitals. Must be your API key's own mode: a ``pk_live_`` key creates
                LIVE offers only, a ``pk_test_`` key TEST offers only.
            dry_run: Optional. ``true`` runs every check a real create makes, image moderation included, and gives the
                same answer, or the same refusal, that the create would. On success it says what the offer would cost
                and how it would be paid (``price``, ``matching_members``, and ``balance`` and ``balance_after``, your
                own balance before and after, or ``card_amount``), marked ``dry_run: true``. Nothing is created, stored
                or charged, and no ``Idempotency-Key`` is needed.
            terms_and_conditions: Up to 500 characters. Example: ``"Valid online only."``
            advertised_name: The business name members see on the offer instead of your organisation's trading name —
                for example when an agency advertises for a client. Up to 100 characters; must not start with http://,
                https:// or www.; no HTML or line breaks. Omit or send empty to show your trading name. You must be
                authorised by the business you name. Invoices and analytics stay in your organisation's name. Example:
                ``"Brighton Bakehouse"``
            button_preset: The words on the offer's button in the Agilis apps and web app: ``claim_offer`` (Claim Offer,
                the default when omitted or empty), ``visit_website`` (Visit our website), ``install_app`` (Install our
                app), ``book_now`` (Book now), ``get_directions`` (Get directions) or ``custom`` (your own words, in
                ``button_text``). Ready-made texts are shown in each member's app language. Whatever the text, the
                button opens your ``url``. Any other value: ``E14``. Example: ``"book_now"``
            button_text: Your own button text: required when ``button_preset`` is ``custom``, ignored otherwise. Plain
                text on one line, 1 to 20 characters after trimming, shown exactly as you write it in every language (it
                is not translated). Missing, empty, with a line break or with HTML: ``E15``; over 20 characters:
                ``E16``. Example: ``"Show this at the bar"``
            gender: Target specific genders. One or more of ``Male``, ``Female``, ``Non-binary``, ``All``. Omitting the
                field, or including ``All``, reaches every gender. Narrowing this reduces the audience and therefore the
                price. Example: ``["Male", "Female"]``
            interests: Target users by interest, using ids from ``GET /interests``. A user matches if they share **any**
                of the interests supplied. Omitting the field applies no interest filter. Narrowing this reduces the
                audience and therefore the price. Example: ``[3, 7]``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Offer created: payment link issued (``E``), or Active/Scheduled if paid from balance (``B``). E2: The
                image failed automated content moderation: nothing created. Choose a different image. E3: Your balance
                (the API key owner's, in the offer's mode) is less than the offer's cost (``payment_method=B`` only).
                LIVE: top up in the Ad Portal and retry. TEST: add free test funds with `POST /balance/test-funds
                <https://www.agilis.dating/api-doc#testFundsSection>`__ (MCP: ``add_test_funds``; no card, nothing
                charged) and retry. LIVE message: "Your balance is insufficient. Please top up and try again." TEST
                message: "Your Test balance is insufficient. Add free test funds with POST /balance/test-funds (MCP:
                add_test_funds) or in the Ad Portal under Balance, then try again." (see `Add Test Funds
                <https://www.agilis.dating/api-doc#testFundsSection>`__). E17: LIVE only: this would go over one of your
                organisation's spending limits (for one listing, a day or a month, the organisation's or the API key
                owner's own). Nothing was created or charged. ``limit`` gives ``applies_to`` (``organisation`` or
                ``person``), ``period`` (``listing``, ``day`` or ``month``), ``amount``, ``spent``, ``price``,
                ``currency``, ``resets_at`` (UTC, ``null`` for one listing) and ``time_zone``. An Org Admin sets limits
                in the Ad Portal under Settings. A dry run returns the same.

        Raises:
            ApiError: E1: One or more inputs are missing or invalid: an invalid datetime, a duration under 60 seconds, a
                radius outside 5 to 30 miles, an oversized image or wrong file type, an unrecognised ``gender`` value,
                an unknown ``interests`` id, or an ``advertised_name`` over 100 characters, starting with http://,
                https:// or www., or containing HTML or a line break. E1: ``start_datetime`` is more than 60 seconds
                before now (UTC): nothing created or charged. Message: "start_datetime cannot be in the past. Use the
                current time or later." E1: A card payment (``payment_method=E``) below Stripe's minimum for your
                currency: nothing created; the message names the minimum. E1: The ``Idempotency-Key`` header is missing.
                Message: "Idempotency-Key header is required." E4: Offer quota limit exceeded: the user or organisation
                has reached its maximum number of offers. E5: No Agilis users match the targeting supplied: nothing
                created. Widen the radius or broaden the ``gender`` or ``interests`` targeting. E6: Your billing
                currency cannot be billed right now: nothing created or charged. The message is either ``Your
                organisation's currency (XYZ) is not one Agilis bills in. An Org Admin can choose a supported billing
                currency in the Ad Portal. You have not been charged.`` or ``Prices in XYZ are temporarily unavailable
                because the exchange rate is out of date. Please try again later. You have not been charged.``, with
                your currency code in place of XYZ. E10: ``push_notification_title`` or ``push_notification_message`` is
                missing or empty: nothing created or charged. The message names the field, for example
                "push_notification_title is required." E11: ``push_notification_title`` or ``push_notification_message``
                is shorter than 5 characters: nothing created or charged. The message names the field. E12:
                ``push_notification_title`` is over 50 characters, or ``push_notification_message`` over 150: nothing
                created or charged. The message names the field and its limit. E13: The notification text failed
                automated content moderation: nothing created or charged. The message names the field, for example
                "push_notification_message can't be used in a notification. Please change it." E14: ``button_preset`` is
                not one of ``claim_offer``, ``visit_website``, ``install_app``, ``book_now``, ``get_directions`` or
                ``custom``: nothing created or charged. E15: ``button_preset`` is ``custom`` and ``button_text`` is
                missing, empty, or contains a line break or HTML: nothing created or charged. Message: "button_text is
                required when button_preset is custom, as plain text on one line." E16: ``button_text`` is over 20
                characters: nothing created or charged. Message: "button_text must be 20 characters or fewer."
                Authentication failure. E1: ``environment`` is not your API key's mode: nothing created or charged. Use
                a key created in that mode. E9: Your organisation has not accepted the current Agilis Advertising Terms
                and Conditions: nothing created or charged. An Org Admin must accept them in the Ad Portal
                (`adportal.agilis.dating <https://adportal.agilis.dating>`__); then retry with the same
                ``Idempotency-Key``. The ``Idempotency-Key`` was reused while the first request is still being
                processed: retry shortly. The ``Idempotency-Key`` was reused with a different payload. Rate limit
                exceeded (60 requests a minute per API key, or repeated invalid keys): wait for the number of seconds in
                Retry-After. Internal server error. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            await self._with_raw_response.create_offer(
                idempotency_key,
                category_id,
                title,
                description,
                push_notification_title,
                push_notification_message,
                url,
                image,
                location,
                radius,
                start_datetime,
                expiry_datetime,
                payment_method,
                environment,
                dry_run=dry_run,
                terms_and_conditions=terms_and_conditions,
                advertised_name=advertised_name,
                button_preset=button_preset,
                button_text=button_text,
                gender=gender,
                interests=interests,
                request_options=request_options,
            ),
        )

    async def delete_offer(
        self, offer_id: int, *, dry_run: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> OffersResponseDeleteOffer:
        """Deletes an offer belonging to the authenticated account, in your API key's mode (an offer of the other mode
        is not found).

        **Awaiting Payment:** the offer's Stripe payment page is closed first, so it can no longer be paid. If Stripe
        reports that the payment has just been completed, or the page cannot be closed, nothing is deleted (``E6``,
        ``E7`` below).

        **Paid offers** (Active, Scheduled or Paused): the offer's Unused Time is credited to your balance in the
        offer's own mode. Unused Time is the part of the scheduled period in which the offer did not run: the time from
        the deletion to the scheduled end, plus any time it spent paused. An offer deleted before it starts is credited
        in full. The credit is net of VAT and goes to your balance, never back to a card.

        Args:
            offer_id: Path parameter. Example: ``45``
            dry_run: Optional. ``true`` answers with what deleting would do, including the Unused Time ``refund`` it
                would credit, marked ``dry_run: true``. Nothing is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Offer deleted successfully.

        Raises:
            ApiError: E1: Invalid input, or "Offer not found": the offer does not belong to this account or is in the
                other mode. E6: The payment for this offer has just been completed, so it is no longer awaiting payment.
                Nothing has been deleted. Retrieve the offer again; if you still delete it, its Unused Time is credited
                to your balance. Rate limit exceeded (60 requests a minute per API key, or repeated invalid keys): wait
                for the number of seconds in Retry-After. E7: The payment page could not be closed. Nothing has been
                deleted. Try again in a few minutes. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_offer(offer_id, dry_run=dry_run, request_options=request_options)
        )

    async def estimate_offer_price(
        self,
        body: OffersPriceEstimateRequest | OffersPriceEstimateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> OffersPriceEstimateResponse:
        """Calculates what an offer will cost before it is created: its size in Ad Units (duration in hours × the number
        of Agilis users it would reach) and what those units cost in money. Only active, non-banned accounts are
        counted. Pass the same ``gender`` and ``interests`` values you intend to create the offer with, otherwise the
        estimate will be higher than the amount actually charged.

        ``price_estimate`` is a number of **Ad Units**, not money. ``estimated_cost`` is the **money** the offer will
        cost, and is the figure to compare with your balance.

        There is no ``currency`` parameter: the estimate is always in your organisation's billing currency, named in the
        response's ``currency`` field.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Estimate calculated successfully.

        Raises:
            ApiError: E1: One or more inputs are missing or invalid, or ``start_datetime`` is in the past (more than 60
                seconds before now). E2: A date/time is not in valid ISO 8601 format. Authentication failure. E1:
                ``environment`` is not your API key's mode. Rate limit exceeded (60 requests a minute per API key, or
                repeated invalid keys): wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode |
                RawError``."""
        return unwrap(await self._with_raw_response.estimate_offer_price(body, request_options=request_options))

    async def get_offer(self, offer_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Offer:
        """Returns one offer, with the same fields as an item of ``GET /offers``, in your API key's mode. An Org Admin's
        key can read any offer in the organisation; other keys read their own offers. Read only: offers cannot be
        edited.

        Args:
            offer_id: Path parameter. Example: ``45``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Offer returned.

        Raises:
            ApiError: Invalid API key or disabled account. E1: "Offer not found": no such offer, or it belongs to
                another account, is in the other mode, or was deleted. Rate limit exceeded (60 requests a minute per API
                key, or repeated invalid keys): wait for the number of seconds in Retry-After. Internal server error.
                ``error`` is ``ReturnCode | RawError``."""
        return unwrap(await self._with_raw_response.get_offer(offer_id, request_options=request_options))

    async def get_offer_analytics(
        self, offer_id: int, interval: IntervalOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> OfferAnalytics:
        """Returns view and click metrics for a specific offer over the requested time interval: the totals, the same
        figures for each day, and who responded by age group and gender. The offer must belong to the account that owns
        the API key and be in the key's mode. These are the figures the Ad Portal's Analytics page shows. Agilis does
        not know whether a click led to a sale, a booking or a visit.

        Args:
            offer_id: Path parameter. Example: ``45``
            interval: One of ``24h``, ``7d``, ``30d``, ``60d``, ``90d`` or ``all``. The period runs back from now:
                ``7d`` is the last 7 × 24 hours.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Analytics returned successfully.

        Raises:
            ApiError: Missing or invalid ``interval``. Invalid API key, disabled account, or the offer does not belong
                to this account or is in the other mode. Rate limit exceeded (60 requests a minute per API key, or
                repeated invalid keys): wait for the number of seconds in Retry-After. Internal server error. ``error``
                is ``ReturnCode | RawError``."""
        return unwrap(
            await self._with_raw_response.get_offer_analytics(offer_id, interval, request_options=request_options)
        )

    async def list_categories(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> CategoriesResponse:
        """Returns all active categories available to the organisation that owns the API key. It is typically called
        before creating an offer, because offer creation requires a valid category ID returned by this endpoint.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Categories retrieved successfully.

        Raises:
            ApiError: Invalid API key or disabled account. Rate limit exceeded (60 requests a minute per API key, or
                repeated invalid keys): wait for the number of seconds in Retry-After. Internal server error. ``error``
                is ``ReturnCode | RawError``."""
        return unwrap(await self._with_raw_response.list_categories(request_options=request_options))

    async def list_interests(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> InterestsResponse:
        """Returns the interests available for offer targeting. Call it before creating an offer if you intend to use
        the optional ``interests`` array, which restricts the offer to users who have selected at least one of the
        interests supplied.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Interests retrieved successfully.

        Raises:
            ApiError: Invalid API key or disabled account. Rate limit exceeded (60 requests a minute per API key, or
                repeated invalid keys): wait for the number of seconds in Retry-After. Internal server error. ``error``
                is ``ReturnCode | RawError``."""
        return unwrap(await self._with_raw_response.list_interests(request_options=request_options))

    async def list_offers(
        self,
        environment: EnvironmentListOffersOrStr,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        offer_status: OfferStatusOrStr | None = None,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> OffersResponseListOffers:
        """Returns a **paginated** list of offers created by the authenticated advertiser for the requested environment,
        newest first. Offers whose image was rejected by content moderation are never created, so they are not returned,
        and deleted offers are excluded. Page through results with ``limit`` and ``cursor``.

        Args:
            environment: ``test`` or ``live`` (case-insensitive). Must be your API key's own mode. Example:
                ``/offers?environment=test``
            limit: Page size. Default ``20``, maximum ``100``.
            cursor: Opaque token from the previous page's ``next_cursor``. Omit for the first page.
            offer_status: Lifecycle filter: ``awaiting_payment``, ``active``, ``paused`` or ``ended``
                (case-insensitive).
            created_after: ISO 8601, UTC. Offers created at or after this time.
            created_before: ISO 8601, UTC. Offers created at or before this time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page returned (empty ``data`` array if none match).

        Raises:
            ApiError: Invalid query parameter (``limit``, ``cursor``, ``offer_status`` or date). Invalid API key or
                disabled account. ``environment`` is not your API key's mode. Rate limit exceeded (60 requests a minute
                per API key, or repeated invalid keys): wait for the number of seconds in Retry-After. Internal server
                error. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            await self._with_raw_response.list_offers(
                environment,
                limit=limit,
                cursor=cursor,
                offer_status=offer_status,
                created_after=created_after,
                created_before=created_before,
                request_options=request_options,
            ),
        )

    async def pause_offer(
        self, offer_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> OffersPauseResponse:
        """Pauses a running offer. The offer must belong to the account that owns the API key and be in the key's mode
        (TEST or LIVE). Any other offer returns HTTP 401 with ``E1``. Time spent paused is Unused Time: it is credited
        to your balance if you later delete the offer.

        Args:
            offer_id: Path parameter. Example: ``45``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Offer paused successfully. E2: Offer has already ended. E3: Offer is already paused. E5: Offer is
                awaiting payment.

        Raises:
            ApiError: E1: Invalid API key, disabled account, or the offer does not belong to this account or is in the
                other mode. Rate limit exceeded (60 requests a minute per API key, or repeated invalid keys): wait for
                the number of seconds in Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(await self._with_raw_response.pause_offer(offer_id, request_options=request_options))

    async def resume_offer(
        self, offer_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> OffersResumeResponse:
        """Resumes a paused offer. The offer must belong to the account that owns the API key and be in the key's mode.
        Any other offer returns HTTP 401 with ``E1``.

        Args:
            offer_id: Path parameter. Example: ``45``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S2: Offer resumed successfully. E2: Offer has already ended. E4: Offer is already running. E5: Offer is
                awaiting payment.

        Raises:
            ApiError: E1: Invalid API key, disabled account, or the offer does not belong to this account or is in the
                other mode. Rate limit exceeded (60 requests a minute per API key, or repeated invalid keys): wait for
                the number of seconds in Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(await self._with_raw_response.resume_offer(offer_id, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOffersWithRawResponse:
        return self._with_raw_response


class OffersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_test_funds(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[BalanceTestFundsResponse, AddTestFundsErrorBody]:
        """**TEST keys only.** Adds free test funds to your own TEST balance (the API key owner's) and to your
        organisation's, so you can create TEST offers and publish TEST events without a card. Nothing is charged, no
        invoice is raised, and a LIVE balance never changes. There is no request body and no limit on how often you call
        it.

        **A fixed amount in your billing currency**, the same every time and never converted: GBP, EUR, USD and CHF
        **100**; CAD, AUD and NZD **200**; PLN and AED **500**; DKK, NOK and SEK **1,000**; MXN **2,000**. Any other
        billing currency: **100**.

        A LIVE key is refused with HTTP 403 and nothing changes: LIVE balances are topped up in the Ad Portal. The
        addition is sent as a ``balance.topped_up`` webhook event in TEST mode, and is listed on the Ad Portal's API
        activity page.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/balance/test-funds"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[BalanceTestFundsResponse],
            error_mapper=add_test_funds_error_mapper,
            request_options=request_options,
        )

    def create_offer(
        self,
        idempotency_key: str,
        category_id: int,
        title: str,
        description: str,
        push_notification_title: str,
        push_notification_message: str,
        url: str,
        image: FileInput,
        location: list[float],
        radius: int,
        start_datetime: RFC3339DateTime,
        expiry_datetime: RFC3339DateTime,
        payment_method: PaymentMethodAgilisAdvertisingRestApiOffersOrStr,
        environment: EnvironmentCreateOfferOrStr,
        *,
        dry_run: bool | None = None,
        terms_and_conditions: str | None = None,
        advertised_name: str | None = None,
        button_preset: ButtonPresetOrStr | None = None,
        button_text: str | None = None,
        gender: list[GenderAllOrStr] | None = None,
        interests: list[int] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[OffersResponse, CreateOfferErrorBody]:
        """Creates a new offer for the authenticated advertiser. The request is sent as ``multipart/form-data`` with the
        offer image supplied as a binary file stream. The image is checked by automated content moderation before the
        offer is created: if it fails, nothing is created and nothing is charged.

        **Paying by Stripe link** (``payment_method=E``): the offer is created in **Awaiting Payment** and the response
        carries a ``payment_url``. Stripe's ``checkout.session.completed`` webhook activates it: **Active** if its start
        has passed, **Scheduled** if not. An organisation registered in the UK pays VAT at 20% on top, as a separate
        line on the Stripe page. Stripe will not take a card payment below its minimum for the currency (for example
        £0.30, US$0.50 or €0.50): such an offer is refused with ``E1``.

        **Paying from balance** (``payment_method=B``): the offer's price is deducted at once, from the balance of the
        offer's own mode (TEST and LIVE balances are separate). Compare your balance with ``estimated_cost`` from the
        price estimate, never ``price_estimate``.

        There is no ``currency`` parameter: every offer is priced and charged in your organisation's billing currency,
        named in the response.

        Args:
            idempotency_key: A unique value you generate per offer (for example a UUID v4). Replaying the same key
                safely retries the request without creating a duplicate offer or a second Stripe payment; the original
                response, including any ``payment_url``, is returned verbatim. Missing: HTTP 400 / ``E1``.
            category_id: A valid category ID from the Category List API. Example: ``1``
            title: Up to 40 characters. Example: ``"20% off summer sale"``
            description: Up to 500 characters. Example: ``"Discount valid through July"``
            push_notification_title: The title of the notification sent to members who chose to get offer notifications,
                shown on their lock screen as you write it (it is not translated). 5 to 50 characters. Missing: ``E10``;
                too short: ``E11``; too long: ``E12``; refused by content moderation: ``E13``. Example: ``"20% off this
                summer"``
            push_notification_message: The notification's message, under the title. 5 to 150 characters; phones cut it
                at about 100, so keep it short. Same return codes as ``push_notification_title``. Example: ``"Show this
                at the till for 20% off everything until the end of July."``
            url: Your offer page. Example: ``"https://advertiseroffer.com"``
            image: JPG, PNG or GIF, maximum 5 MB, sent as a binary file stream. Recommended size: ``1080x1080px``
            location: Latitude and longitude as two values. Example: ``[51.5074, -0.1278]``
            radius: Radius in miles, minimum 5, maximum 30. Example: ``10``
            start_datetime: ISO 8601, UTC. Now or later: a start more than 60 seconds before now (UTC) is refused with
                ``E1``. Example: ``"2027-07-10T08:00:00Z"``
            expiry_datetime: ISO 8601, UTC; at least 60 seconds after ``start_datetime``. Example:
                ``"2027-07-12T20:30:00Z"``
            payment_method: ``E`` = Stripe payment link by email; ``B`` = deduct from your own balance: the balance of
                the person who owns the API key, in the offer's mode (TEST and LIVE balances are separate). The
                Organisation balance in the Ad Portal is everyone's balances added together, not a shared wallet. For
                ``E``, an organisation registered in the UK is charged VAT at 20% on top, as a separate line on the
                Stripe payment page. The offer's price and balance stay net of VAT.
            environment: ``TEST`` or ``LIVE``, in capitals. Must be your API key's own mode: a ``pk_live_`` key creates
                LIVE offers only, a ``pk_test_`` key TEST offers only.
            dry_run: Optional. ``true`` runs every check a real create makes, image moderation included, and gives the
                same answer, or the same refusal, that the create would. On success it says what the offer would cost
                and how it would be paid (``price``, ``matching_members``, and ``balance`` and ``balance_after``, your
                own balance before and after, or ``card_amount``), marked ``dry_run: true``. Nothing is created, stored
                or charged, and no ``Idempotency-Key`` is needed.
            terms_and_conditions: Up to 500 characters. Example: ``"Valid online only."``
            advertised_name: The business name members see on the offer instead of your organisation's trading name —
                for example when an agency advertises for a client. Up to 100 characters; must not start with http://,
                https:// or www.; no HTML or line breaks. Omit or send empty to show your trading name. You must be
                authorised by the business you name. Invoices and analytics stay in your organisation's name. Example:
                ``"Brighton Bakehouse"``
            button_preset: The words on the offer's button in the Agilis apps and web app: ``claim_offer`` (Claim Offer,
                the default when omitted or empty), ``visit_website`` (Visit our website), ``install_app`` (Install our
                app), ``book_now`` (Book now), ``get_directions`` (Get directions) or ``custom`` (your own words, in
                ``button_text``). Ready-made texts are shown in each member's app language. Whatever the text, the
                button opens your ``url``. Any other value: ``E14``. Example: ``"book_now"``
            button_text: Your own button text: required when ``button_preset`` is ``custom``, ignored otherwise. Plain
                text on one line, 1 to 20 characters after trimming, shown exactly as you write it in every language (it
                is not translated). Missing, empty, with a line break or with HTML: ``E15``; over 20 characters:
                ``E16``. Example: ``"Show this at the bar"``
            gender: Target specific genders. One or more of ``Male``, ``Female``, ``Non-binary``, ``All``. Omitting the
                field, or including ``All``, reaches every gender. Narrowing this reduces the audience and therefore the
                price. Example: ``["Male", "Female"]``
            interests: Target users by interest, using ids from ``GET /interests``. A user matches if they share **any**
                of the interests supplied. Omitting the field applies no interest filter. Narrowing this reduces the
                audience and therefore the price. Example: ``[3, 7]``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/offers"),
            query_params=[param[bool | None]("dry_run", dry_run)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=multipart_body(
                param[int]("category_id", category_id),
                param[str]("title", title),
                param[str]("description", description),
                param[str]("push_notification_title", push_notification_title),
                param[str]("push_notification_message", push_notification_message),
                param[str]("url", url),
                file_part("image", image),
                param[list[float]]("location", location),
                param[int]("radius", radius),
                param[RFC3339DateTime]("start_datetime", start_datetime),
                param[RFC3339DateTime]("expiry_datetime", expiry_datetime),
                param[PaymentMethodAgilisAdvertisingRestApiOffersOrStr]("payment_method", payment_method),
                param[EnvironmentCreateOfferOrStr]("environment", environment),
                param[str | None]("terms_and_conditions", terms_and_conditions),
                param[str | None]("advertised_name", advertised_name),
                param[ButtonPresetOrStr | None]("button_preset", button_preset),
                param[str | None]("button_text", button_text),
                param[list[GenderAllOrStr] | None]("gender", gender),
                param[list[int] | None]("interests", interests),
            ),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[OffersResponse],
            error_mapper=create_offer_error_mapper,
            request_options=request_options,
        )

    def delete_offer(
        self, offer_id: int, *, dry_run: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[OffersResponseDeleteOffer, DeleteOfferErrorBody]:
        """Deletes an offer belonging to the authenticated account, in your API key's mode (an offer of the other mode
        is not found).

        **Awaiting Payment:** the offer's Stripe payment page is closed first, so it can no longer be paid. If Stripe
        reports that the payment has just been completed, or the page cannot be closed, nothing is deleted (``E6``,
        ``E7`` below).

        **Paid offers** (Active, Scheduled or Paused): the offer's Unused Time is credited to your balance in the
        offer's own mode. Unused Time is the part of the scheduled period in which the offer did not run: the time from
        the deletion to the scheduled end, plus any time it spent paused. An offer deleted before it starts is credited
        in full. The credit is net of VAT and goes to your balance, never back to a card.

        Args:
            offer_id: Path parameter. Example: ``45``
            dry_run: Optional. ``true`` answers with what deleting would do, including the Unused Time ``refund`` it
                would credit, marked ``dry_run: true``. Nothing is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/offers/{offer_id}"),
            path_params=[param[int]("offer_id", offer_id)],
            query_params=[param[bool | None]("dry_run", dry_run)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[OffersResponseDeleteOffer],
            error_mapper=delete_offer_error_mapper,
            request_options=request_options,
        )

    def estimate_offer_price(
        self,
        body: OffersPriceEstimateRequest | OffersPriceEstimateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[OffersPriceEstimateResponse, EstimateOfferPriceErrorBody]:
        """Calculates what an offer will cost before it is created: its size in Ad Units (duration in hours × the number
        of Agilis users it would reach) and what those units cost in money. Only active, non-banned accounts are
        counted. Pass the same ``gender`` and ``interests`` values you intend to create the offer with, otherwise the
        estimate will be higher than the amount actually charged.

        ``price_estimate`` is a number of **Ad Units**, not money. ``estimated_cost`` is the **money** the offer will
        cost, and is the figure to compare with your balance.

        There is no ``currency`` parameter: the estimate is always in your organisation's billing currency, named in the
        response's ``currency`` field.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/offers/price-estimate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OffersPriceEstimateRequest | OffersPriceEstimateRequestDict](body),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[OffersPriceEstimateResponse],
            error_mapper=estimate_offer_price_error_mapper,
            request_options=request_options,
        )

    def get_offer(
        self, offer_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Offer, GetOfferErrorBody]:
        """Returns one offer, with the same fields as an item of ``GET /offers``, in your API key's mode. An Org Admin's
        key can read any offer in the organisation; other keys read their own offers. Read only: offers cannot be
        edited.

        Args:
            offer_id: Path parameter. Example: ``45``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/offers/{offer_id}"),
            path_params=[param[int]("offer_id", offer_id)],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[Offer],
            error_mapper=get_offer_error_mapper,
            request_options=request_options,
        )

    def get_offer_analytics(
        self, offer_id: int, interval: IntervalOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[OfferAnalytics, GetOfferAnalyticsErrorBody]:
        """Returns view and click metrics for a specific offer over the requested time interval: the totals, the same
        figures for each day, and who responded by age group and gender. The offer must belong to the account that owns
        the API key and be in the key's mode. These are the figures the Ad Portal's Analytics page shows. Agilis does
        not know whether a click led to a sale, a booking or a visit.

        Args:
            offer_id: Path parameter. Example: ``45``
            interval: One of ``24h``, ``7d``, ``30d``, ``60d``, ``90d`` or ``all``. The period runs back from now:
                ``7d`` is the last 7 × 24 hours.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/offers/{offer_id}/analytics"),
            path_params=[param[int]("offer_id", offer_id)],
            query_params=[param[IntervalOrStr]("interval", interval)],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[OfferAnalytics],
            error_mapper=get_offer_analytics_error_mapper,
            request_options=request_options,
        )

    def list_categories(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CategoriesResponse, ListCategoriesErrorBody]:
        """Returns all active categories available to the organisation that owns the API key. It is typically called
        before creating an offer, because offer creation requires a valid category ID returned by this endpoint.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/categories"),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[CategoriesResponse],
            error_mapper=list_categories_error_mapper,
            request_options=request_options,
        )

    def list_interests(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[InterestsResponse, ListInterestsErrorBody]:
        """Returns the interests available for offer targeting. Call it before creating an offer if you intend to use
        the optional ``interests`` array, which restricts the offer to users who have selected at least one of the
        interests supplied.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/interests"),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[InterestsResponse],
            error_mapper=list_interests_error_mapper,
            request_options=request_options,
        )

    def list_offers(
        self,
        environment: EnvironmentListOffersOrStr,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        offer_status: OfferStatusOrStr | None = None,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[OffersResponseListOffers, ListOffersErrorBody]:
        """Returns a **paginated** list of offers created by the authenticated advertiser for the requested environment,
        newest first. Offers whose image was rejected by content moderation are never created, so they are not returned,
        and deleted offers are excluded. Page through results with ``limit`` and ``cursor``.

        Args:
            environment: ``test`` or ``live`` (case-insensitive). Must be your API key's own mode. Example:
                ``/offers?environment=test``
            limit: Page size. Default ``20``, maximum ``100``.
            cursor: Opaque token from the previous page's ``next_cursor``. Omit for the first page.
            offer_status: Lifecycle filter: ``awaiting_payment``, ``active``, ``paused`` or ``ended``
                (case-insensitive).
            created_after: ISO 8601, UTC. Offers created at or after this time.
            created_before: ISO 8601, UTC. Offers created at or before this time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/offers"),
            query_params=[
                param[EnvironmentListOffersOrStr]("environment", environment),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[OfferStatusOrStr | None]("offer_status", offer_status),
                param[RFC3339DateTime | None]("created_after", created_after),
                param[RFC3339DateTime | None]("created_before", created_before),
            ],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[OffersResponseListOffers],
            error_mapper=list_offers_error_mapper,
            request_options=request_options,
        )

    def pause_offer(
        self, offer_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[OffersPauseResponse, PauseOfferErrorBody]:
        """Pauses a running offer. The offer must belong to the account that owns the API key and be in the key's mode
        (TEST or LIVE). Any other offer returns HTTP 401 with ``E1``. Time spent paused is Unused Time: it is credited
        to your balance if you later delete the offer.

        Args:
            offer_id: Path parameter. Example: ``45``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/offers/{offer_id}/pause"),
            path_params=[param[int]("offer_id", offer_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[OffersPauseResponse],
            error_mapper=pause_offer_error_mapper,
            request_options=request_options,
        )

    def resume_offer(
        self, offer_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[OffersResumeResponse, ResumeOfferErrorBody]:
        """Resumes a paused offer. The offer must belong to the account that owns the API key and be in the key's mode.
        Any other offer returns HTTP 401 with ``E1``.

        Args:
            offer_id: Path parameter. Example: ``45``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/offers/{offer_id}/resume"),
            path_params=[param[int]("offer_id", offer_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[OffersResumeResponse],
            error_mapper=resume_offer_error_mapper,
            request_options=request_options,
        )


class AsyncOffersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_test_funds(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[BalanceTestFundsResponse, AddTestFundsErrorBody]:
        """**TEST keys only.** Adds free test funds to your own TEST balance (the API key owner's) and to your
        organisation's, so you can create TEST offers and publish TEST events without a card. Nothing is charged, no
        invoice is raised, and a LIVE balance never changes. There is no request body and no limit on how often you call
        it.

        **A fixed amount in your billing currency**, the same every time and never converted: GBP, EUR, USD and CHF
        **100**; CAD, AUD and NZD **200**; PLN and AED **500**; DKK, NOK and SEK **1,000**; MXN **2,000**. Any other
        billing currency: **100**.

        A LIVE key is refused with HTTP 403 and nothing changes: LIVE balances are topped up in the Ad Portal. The
        addition is sent as a ``balance.topped_up`` webhook event in TEST mode, and is listed on the Ad Portal's API
        activity page.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/balance/test-funds"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[BalanceTestFundsResponse],
            error_mapper=add_test_funds_error_mapper,
            request_options=request_options,
        )

    async def create_offer(
        self,
        idempotency_key: str,
        category_id: int,
        title: str,
        description: str,
        push_notification_title: str,
        push_notification_message: str,
        url: str,
        image: AsyncFileInput,
        location: list[float],
        radius: int,
        start_datetime: RFC3339DateTime,
        expiry_datetime: RFC3339DateTime,
        payment_method: PaymentMethodAgilisAdvertisingRestApiOffersOrStr,
        environment: EnvironmentCreateOfferOrStr,
        *,
        dry_run: bool | None = None,
        terms_and_conditions: str | None = None,
        advertised_name: str | None = None,
        button_preset: ButtonPresetOrStr | None = None,
        button_text: str | None = None,
        gender: list[GenderAllOrStr] | None = None,
        interests: list[int] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[OffersResponse, CreateOfferErrorBody]:
        """Creates a new offer for the authenticated advertiser. The request is sent as ``multipart/form-data`` with the
        offer image supplied as a binary file stream. The image is checked by automated content moderation before the
        offer is created: if it fails, nothing is created and nothing is charged.

        **Paying by Stripe link** (``payment_method=E``): the offer is created in **Awaiting Payment** and the response
        carries a ``payment_url``. Stripe's ``checkout.session.completed`` webhook activates it: **Active** if its start
        has passed, **Scheduled** if not. An organisation registered in the UK pays VAT at 20% on top, as a separate
        line on the Stripe page. Stripe will not take a card payment below its minimum for the currency (for example
        £0.30, US$0.50 or €0.50): such an offer is refused with ``E1``.

        **Paying from balance** (``payment_method=B``): the offer's price is deducted at once, from the balance of the
        offer's own mode (TEST and LIVE balances are separate). Compare your balance with ``estimated_cost`` from the
        price estimate, never ``price_estimate``.

        There is no ``currency`` parameter: every offer is priced and charged in your organisation's billing currency,
        named in the response.

        Args:
            idempotency_key: A unique value you generate per offer (for example a UUID v4). Replaying the same key
                safely retries the request without creating a duplicate offer or a second Stripe payment; the original
                response, including any ``payment_url``, is returned verbatim. Missing: HTTP 400 / ``E1``.
            category_id: A valid category ID from the Category List API. Example: ``1``
            title: Up to 40 characters. Example: ``"20% off summer sale"``
            description: Up to 500 characters. Example: ``"Discount valid through July"``
            push_notification_title: The title of the notification sent to members who chose to get offer notifications,
                shown on their lock screen as you write it (it is not translated). 5 to 50 characters. Missing: ``E10``;
                too short: ``E11``; too long: ``E12``; refused by content moderation: ``E13``. Example: ``"20% off this
                summer"``
            push_notification_message: The notification's message, under the title. 5 to 150 characters; phones cut it
                at about 100, so keep it short. Same return codes as ``push_notification_title``. Example: ``"Show this
                at the till for 20% off everything until the end of July."``
            url: Your offer page. Example: ``"https://advertiseroffer.com"``
            image: JPG, PNG or GIF, maximum 5 MB, sent as a binary file stream. Recommended size: ``1080x1080px``
            location: Latitude and longitude as two values. Example: ``[51.5074, -0.1278]``
            radius: Radius in miles, minimum 5, maximum 30. Example: ``10``
            start_datetime: ISO 8601, UTC. Now or later: a start more than 60 seconds before now (UTC) is refused with
                ``E1``. Example: ``"2027-07-10T08:00:00Z"``
            expiry_datetime: ISO 8601, UTC; at least 60 seconds after ``start_datetime``. Example:
                ``"2027-07-12T20:30:00Z"``
            payment_method: ``E`` = Stripe payment link by email; ``B`` = deduct from your own balance: the balance of
                the person who owns the API key, in the offer's mode (TEST and LIVE balances are separate). The
                Organisation balance in the Ad Portal is everyone's balances added together, not a shared wallet. For
                ``E``, an organisation registered in the UK is charged VAT at 20% on top, as a separate line on the
                Stripe payment page. The offer's price and balance stay net of VAT.
            environment: ``TEST`` or ``LIVE``, in capitals. Must be your API key's own mode: a ``pk_live_`` key creates
                LIVE offers only, a ``pk_test_`` key TEST offers only.
            dry_run: Optional. ``true`` runs every check a real create makes, image moderation included, and gives the
                same answer, or the same refusal, that the create would. On success it says what the offer would cost
                and how it would be paid (``price``, ``matching_members``, and ``balance`` and ``balance_after``, your
                own balance before and after, or ``card_amount``), marked ``dry_run: true``. Nothing is created, stored
                or charged, and no ``Idempotency-Key`` is needed.
            terms_and_conditions: Up to 500 characters. Example: ``"Valid online only."``
            advertised_name: The business name members see on the offer instead of your organisation's trading name —
                for example when an agency advertises for a client. Up to 100 characters; must not start with http://,
                https:// or www.; no HTML or line breaks. Omit or send empty to show your trading name. You must be
                authorised by the business you name. Invoices and analytics stay in your organisation's name. Example:
                ``"Brighton Bakehouse"``
            button_preset: The words on the offer's button in the Agilis apps and web app: ``claim_offer`` (Claim Offer,
                the default when omitted or empty), ``visit_website`` (Visit our website), ``install_app`` (Install our
                app), ``book_now`` (Book now), ``get_directions`` (Get directions) or ``custom`` (your own words, in
                ``button_text``). Ready-made texts are shown in each member's app language. Whatever the text, the
                button opens your ``url``. Any other value: ``E14``. Example: ``"book_now"``
            button_text: Your own button text: required when ``button_preset`` is ``custom``, ignored otherwise. Plain
                text on one line, 1 to 20 characters after trimming, shown exactly as you write it in every language (it
                is not translated). Missing, empty, with a line break or with HTML: ``E15``; over 20 characters:
                ``E16``. Example: ``"Show this at the bar"``
            gender: Target specific genders. One or more of ``Male``, ``Female``, ``Non-binary``, ``All``. Omitting the
                field, or including ``All``, reaches every gender. Narrowing this reduces the audience and therefore the
                price. Example: ``["Male", "Female"]``
            interests: Target users by interest, using ids from ``GET /interests``. A user matches if they share **any**
                of the interests supplied. Omitting the field applies no interest filter. Narrowing this reduces the
                audience and therefore the price. Example: ``[3, 7]``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/offers"),
            query_params=[param[bool | None]("dry_run", dry_run)],
            headers=[param[str]("Idempotency-Key", idempotency_key)],
            body=multipart_body(
                param[int]("category_id", category_id),
                param[str]("title", title),
                param[str]("description", description),
                param[str]("push_notification_title", push_notification_title),
                param[str]("push_notification_message", push_notification_message),
                param[str]("url", url),
                file_part("image", image),
                param[list[float]]("location", location),
                param[int]("radius", radius),
                param[RFC3339DateTime]("start_datetime", start_datetime),
                param[RFC3339DateTime]("expiry_datetime", expiry_datetime),
                param[PaymentMethodAgilisAdvertisingRestApiOffersOrStr]("payment_method", payment_method),
                param[EnvironmentCreateOfferOrStr]("environment", environment),
                param[str | None]("terms_and_conditions", terms_and_conditions),
                param[str | None]("advertised_name", advertised_name),
                param[ButtonPresetOrStr | None]("button_preset", button_preset),
                param[str | None]("button_text", button_text),
                param[list[GenderAllOrStr] | None]("gender", gender),
                param[list[int] | None]("interests", interests),
            ),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[OffersResponse],
            error_mapper=create_offer_error_mapper,
            request_options=request_options,
        )

    async def delete_offer(
        self, offer_id: int, *, dry_run: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[OffersResponseDeleteOffer, DeleteOfferErrorBody]:
        """Deletes an offer belonging to the authenticated account, in your API key's mode (an offer of the other mode
        is not found).

        **Awaiting Payment:** the offer's Stripe payment page is closed first, so it can no longer be paid. If Stripe
        reports that the payment has just been completed, or the page cannot be closed, nothing is deleted (``E6``,
        ``E7`` below).

        **Paid offers** (Active, Scheduled or Paused): the offer's Unused Time is credited to your balance in the
        offer's own mode. Unused Time is the part of the scheduled period in which the offer did not run: the time from
        the deletion to the scheduled end, plus any time it spent paused. An offer deleted before it starts is credited
        in full. The credit is net of VAT and goes to your balance, never back to a card.

        Args:
            offer_id: Path parameter. Example: ``45``
            dry_run: Optional. ``true`` answers with what deleting would do, including the Unused Time ``refund`` it
                would credit, marked ``dry_run: true``. Nothing is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/offers/{offer_id}"),
            path_params=[param[int]("offer_id", offer_id)],
            query_params=[param[bool | None]("dry_run", dry_run)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[OffersResponseDeleteOffer],
            error_mapper=delete_offer_error_mapper,
            request_options=request_options,
        )

    async def estimate_offer_price(
        self,
        body: OffersPriceEstimateRequest | OffersPriceEstimateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[OffersPriceEstimateResponse, EstimateOfferPriceErrorBody]:
        """Calculates what an offer will cost before it is created: its size in Ad Units (duration in hours × the number
        of Agilis users it would reach) and what those units cost in money. Only active, non-banned accounts are
        counted. Pass the same ``gender`` and ``interests`` values you intend to create the offer with, otherwise the
        estimate will be higher than the amount actually charged.

        ``price_estimate`` is a number of **Ad Units**, not money. ``estimated_cost`` is the **money** the offer will
        cost, and is the figure to compare with your balance.

        There is no ``currency`` parameter: the estimate is always in your organisation's billing currency, named in the
        response's ``currency`` field.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/offers/price-estimate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OffersPriceEstimateRequest | OffersPriceEstimateRequestDict](body),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[OffersPriceEstimateResponse],
            error_mapper=estimate_offer_price_error_mapper,
            request_options=request_options,
        )

    async def get_offer(
        self, offer_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Offer, GetOfferErrorBody]:
        """Returns one offer, with the same fields as an item of ``GET /offers``, in your API key's mode. An Org Admin's
        key can read any offer in the organisation; other keys read their own offers. Read only: offers cannot be
        edited.

        Args:
            offer_id: Path parameter. Example: ``45``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/offers/{offer_id}"),
            path_params=[param[int]("offer_id", offer_id)],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[Offer],
            error_mapper=get_offer_error_mapper,
            request_options=request_options,
        )

    async def get_offer_analytics(
        self, offer_id: int, interval: IntervalOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[OfferAnalytics, GetOfferAnalyticsErrorBody]:
        """Returns view and click metrics for a specific offer over the requested time interval: the totals, the same
        figures for each day, and who responded by age group and gender. The offer must belong to the account that owns
        the API key and be in the key's mode. These are the figures the Ad Portal's Analytics page shows. Agilis does
        not know whether a click led to a sale, a booking or a visit.

        Args:
            offer_id: Path parameter. Example: ``45``
            interval: One of ``24h``, ``7d``, ``30d``, ``60d``, ``90d`` or ``all``. The period runs back from now:
                ``7d`` is the last 7 × 24 hours.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/offers/{offer_id}/analytics"),
            path_params=[param[int]("offer_id", offer_id)],
            query_params=[param[IntervalOrStr]("interval", interval)],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[OfferAnalytics],
            error_mapper=get_offer_analytics_error_mapper,
            request_options=request_options,
        )

    async def list_categories(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CategoriesResponse, ListCategoriesErrorBody]:
        """Returns all active categories available to the organisation that owns the API key. It is typically called
        before creating an offer, because offer creation requires a valid category ID returned by this endpoint.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/categories"),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[CategoriesResponse],
            error_mapper=list_categories_error_mapper,
            request_options=request_options,
        )

    async def list_interests(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[InterestsResponse, ListInterestsErrorBody]:
        """Returns the interests available for offer targeting. Call it before creating an offer if you intend to use
        the optional ``interests`` array, which restricts the offer to users who have selected at least one of the
        interests supplied.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/interests"),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[InterestsResponse],
            error_mapper=list_interests_error_mapper,
            request_options=request_options,
        )

    async def list_offers(
        self,
        environment: EnvironmentListOffersOrStr,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        offer_status: OfferStatusOrStr | None = None,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[OffersResponseListOffers, ListOffersErrorBody]:
        """Returns a **paginated** list of offers created by the authenticated advertiser for the requested environment,
        newest first. Offers whose image was rejected by content moderation are never created, so they are not returned,
        and deleted offers are excluded. Page through results with ``limit`` and ``cursor``.

        Args:
            environment: ``test`` or ``live`` (case-insensitive). Must be your API key's own mode. Example:
                ``/offers?environment=test``
            limit: Page size. Default ``20``, maximum ``100``.
            cursor: Opaque token from the previous page's ``next_cursor``. Omit for the first page.
            offer_status: Lifecycle filter: ``awaiting_payment``, ``active``, ``paused`` or ``ended``
                (case-insensitive).
            created_after: ISO 8601, UTC. Offers created at or after this time.
            created_before: ISO 8601, UTC. Offers created at or before this time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/offers"),
            query_params=[
                param[EnvironmentListOffersOrStr]("environment", environment),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[OfferStatusOrStr | None]("offer_status", offer_status),
                param[RFC3339DateTime | None]("created_after", created_after),
                param[RFC3339DateTime | None]("created_before", created_before),
            ],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[OffersResponseListOffers],
            error_mapper=list_offers_error_mapper,
            request_options=request_options,
        )

    async def pause_offer(
        self, offer_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[OffersPauseResponse, PauseOfferErrorBody]:
        """Pauses a running offer. The offer must belong to the account that owns the API key and be in the key's mode
        (TEST or LIVE). Any other offer returns HTTP 401 with ``E1``. Time spent paused is Unused Time: it is credited
        to your balance if you later delete the offer.

        Args:
            offer_id: Path parameter. Example: ``45``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/offers/{offer_id}/pause"),
            path_params=[param[int]("offer_id", offer_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[OffersPauseResponse],
            error_mapper=pause_offer_error_mapper,
            request_options=request_options,
        )

    async def resume_offer(
        self, offer_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[OffersResumeResponse, ResumeOfferErrorBody]:
        """Resumes a paused offer. The offer must belong to the account that owns the API key and be in the key's mode.
        Any other offer returns HTTP 401 with ``E1``.

        Args:
            offer_id: Path parameter. Example: ``45``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/offers/{offer_id}/resume"),
            path_params=[param[int]("offer_id", offer_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[OffersResumeResponse],
            error_mapper=resume_offer_error_mapper,
            request_options=request_options,
        )
