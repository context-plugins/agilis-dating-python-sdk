from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_webhook_endpoint_error import CreateWebhookEndpointErrorBody, create_webhook_endpoint_error_mapper
from ..errors.delete_webhook_endpoint_error import DeleteWebhookEndpointErrorBody, delete_webhook_endpoint_error_mapper
from ..errors.get_webhook_endpoint_error import GetWebhookEndpointErrorBody, get_webhook_endpoint_error_mapper
from ..errors.get_webhook_event_error import GetWebhookEventErrorBody, get_webhook_event_error_mapper
from ..errors.list_webhook_endpoints_error import ListWebhookEndpointsErrorBody, list_webhook_endpoints_error_mapper
from ..errors.list_webhook_events_error import ListWebhookEventsErrorBody, list_webhook_events_error_mapper
from ..errors.resend_webhook_event_error import ResendWebhookEventErrorBody, resend_webhook_event_error_mapper
from ..errors.roll_webhook_secret_error import RollWebhookSecretErrorBody, roll_webhook_secret_error_mapper
from ..errors.send_test_webhook_error import SendTestWebhookErrorBody, send_test_webhook_error_mapper
from ..errors.update_webhook_endpoint_error import UpdateWebhookEndpointErrorBody, update_webhook_endpoint_error_mapper
from ..models.enums.type_list_webhook_events import TypeListWebhookEventsOrStr
from ..models.webhook_endpoints_request import WebhookEndpointsRequest, WebhookEndpointsRequestDict
from ..models.webhook_endpoints_request_update_webhook_endpoint import (
    WebhookEndpointsRequestUpdateWebhookEndpoint,
    WebhookEndpointsRequestUpdateWebhookEndpointDict,
)
from ..models.webhook_endpoints_response import WebhookEndpointsResponse
from ..models.webhook_endpoints_response_create_webhook_endpoint import WebhookEndpointsResponseCreateWebhookEndpoint
from ..models.webhook_endpoints_response_delete_webhook_endpoint import WebhookEndpointsResponseDeleteWebhookEndpoint
from ..models.webhook_endpoints_response_with_id import WebhookEndpointsResponseWithId
from ..models.webhook_endpoints_roll_secret_request import (
    WebhookEndpointsRollSecretRequest,
    WebhookEndpointsRollSecretRequestDict,
)
from ..models.webhook_endpoints_roll_secret_response import WebhookEndpointsRollSecretResponse
from ..models.webhook_endpoints_test_request import WebhookEndpointsTestRequest, WebhookEndpointsTestRequestDict
from ..models.webhook_endpoints_test_response import WebhookEndpointsTestResponse
from ..models.webhook_events_resend_request import WebhookEventsResendRequest, WebhookEventsResendRequestDict
from ..models.webhook_events_resend_response import WebhookEventsResendResponse
from ..models.webhook_events_response import WebhookEventsResponse
from ..models.webhook_events_response_get_webhook_event import WebhookEventsResponseGetWebhookEvent
from ..server.server import Server


class WebhooksApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WebhooksApiWithRawResponse(client, server, auth)

    def create_webhook_endpoint(
        self,
        body: WebhookEndpointsRequest | WebhookEndpointsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WebhookEndpointsResponseCreateWebhookEndpoint:
        """Adds an endpoint that Agilis will send events to. **The response includes ``secret``, shown only this once:**
        store it safely and use it to check the ``Agilis-Signature`` header of every event. Up to 16 endpoints per mode.
        Org Admin and Developer API keys only; an Advertiser's key is refused (HTTP 403, ``E2``). Endpoints belong to
        the organisation and to your key's mode: a TEST key sees TEST endpoints only.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Endpoint created. It starts receiving events straight away.

        Raises:
            ApiError: E1: Invalid ``url``, ``enabled_events`` or ``description``. The ``message`` says which. Invalid or
                missing API key, or a disabled account. Every bad key gets the same 401. E2: The key is not an Org
                Admin's or a Developer's. E4: Your organisation already has 16 endpoints in this mode. Delete one first.
                Rate limit exceeded (60 requests a minute per API key, or repeated invalid keys): wait for the number of
                seconds in Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(self._with_raw_response.create_webhook_endpoint(body, request_options=request_options))

    def delete_webhook_endpoint(
        self, endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> WebhookEndpointsResponseDeleteWebhookEndpoint:
        """Deletes an endpoint. Nothing more is sent to it, including retries already scheduled. This cannot be undone.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Endpoint deleted.

        Raises:
            ApiError: Invalid or missing API key, or a disabled account. Every bad key gets the same 401. E2: The key is
                not an Org Admin's or a Developer's. E3: Not found in this organisation and mode (HTTP 404). Rate limit
                exceeded (60 requests a minute per API key, or repeated invalid keys): wait for the number of seconds in
                Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(self._with_raw_response.delete_webhook_endpoint(endpoint_id, request_options=request_options))

    def get_webhook_endpoint(
        self, endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> WebhookEndpointsResponseWithId:
        """One endpoint, without its secret. ``failing_since`` is when deliveries to it started failing (``null`` while
        they succeed); ``disabled_by`` is ``business`` when you turned it off, ``system`` when Agilis turned it off
        after 3 days of failures, or ``agilis`` when Agilis support did.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Endpoint returned.

        Raises:
            ApiError: Invalid or missing API key, or a disabled account. Every bad key gets the same 401. E2: The key is
                not an Org Admin's or a Developer's. E3: Not found in this organisation and mode (HTTP 404). Rate limit
                exceeded (60 requests a minute per API key, or repeated invalid keys): wait for the number of seconds in
                Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(self._with_raw_response.get_webhook_endpoint(endpoint_id, request_options=request_options))

    def get_webhook_event(
        self, webhook_event_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> WebhookEventsResponseGetWebhookEvent:
        """One webhook event: what was sent, and each delivery's status, attempts and last result.

        Args:
            webhook_event_id: The webhook event id. Example: ``whevt_01JD2Y8B3C4D5E6F7G8H9J0K1M``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Event returned.

        Raises:
            ApiError: Invalid or missing API key, or a disabled account. Every bad key gets the same 401. E2: The key is
                not an Org Admin's or a Developer's. E3: Not found in this organisation and mode (HTTP 404). Rate limit
                exceeded (60 requests a minute per API key, or repeated invalid keys): wait for the number of seconds in
                Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(self._with_raw_response.get_webhook_event(webhook_event_id, request_options=request_options))

    def list_webhook_endpoints(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> WebhookEndpointsResponse:
        """Your organisation's webhook endpoints in your key's mode. The signing secret is never returned here: it is
        shown only when the endpoint is created and when its secret is rolled. Org Admin and Developer API keys only; an
        Advertiser's key is refused (HTTP 403, ``E2``). Endpoints belong to the organisation and to your key's mode: a
        TEST key sees TEST endpoints only.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Endpoints returned (up to 16).

        Raises:
            ApiError: Invalid or missing API key, or a disabled account. Every bad key gets the same 401. E2: The key is
                not an Org Admin's or a Developer's. Rate limit exceeded (60 requests a minute per API key, or repeated
                invalid keys): wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(self._with_raw_response.list_webhook_endpoints(request_options=request_options))

    def list_webhook_events(
        self,
        *,
        type_: TypeListWebhookEventsOrStr | None = None,
        delivery_success: bool | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WebhookEventsResponse:
        """Webhook events of the last 30 days in your key's mode, newest first, each with its deliveries to your
        endpoints. Use it to find events your server missed. Org Admin and Developer API keys only; an Advertiser's key
        is refused (HTTP 403, ``E2``). Endpoints belong to the organisation and to your key's mode: a TEST key sees TEST
        endpoints only.

        Args:
            type_: Only events of this type.
            delivery_success: ``false``: only events not yet delivered to every endpoint. ``true``: only events
                delivered everywhere.
            limit: Page size, 1 to 100. Default 20.
            cursor: The ``next_cursor`` of the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Events returned.

        Raises:
            ApiError: E1: Invalid filter, ``limit`` or ``cursor``. Invalid or missing API key, or a disabled account.
                Every bad key gets the same 401. E2: The key is not an Org Admin's or a Developer's. Rate limit exceeded
                (60 requests a minute per API key, or repeated invalid keys): wait for the number of seconds in
                Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            self._with_raw_response.list_webhook_events(
                type_=type_,
                delivery_success=delivery_success,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    def resend_webhook_event(
        self,
        webhook_event_id: str,
        *,
        body: WebhookEventsResendRequest | WebhookEventsResendRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WebhookEventsResendResponse:
        """Sends an event again now, exactly as first sent (same ``id``, so your server can recognise a repeat), to one
        endpoint or to every endpoint it went to. Events can be resent for 15 days. Endpoints that are turned off are
        skipped.

        Args:
            webhook_event_id: The webhook event id. Example: ``whevt_01JD2Y8B3C4D5E6F7G8H9J0K1M``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Sent. ``deliveries`` has each result.

        Raises:
            ApiError: Invalid or missing API key, or a disabled account. Every bad key gets the same 401. E2: The key is
                not an Org Admin's or a Developer's. E3: Not found in this organisation and mode (HTTP 404). E2: The
                event is more than 15 days old, is still being sent for the first time, or went to no endpoint (give
                ``endpoint_id``). Rate limit exceeded (60 requests a minute per API key, or repeated invalid keys): wait
                for the number of seconds in Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            self._with_raw_response.resend_webhook_event(webhook_event_id, body=body, request_options=request_options)
        )

    def roll_webhook_secret(
        self,
        endpoint_id: str,
        *,
        body: WebhookEndpointsRollSecretRequest | WebhookEndpointsRollSecretRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WebhookEndpointsRollSecretResponse:
        """Replaces an endpoint's signing secret. **The new secret is in the response, shown only this once.** Until
        ``expires_in`` passes, every event is signed with both the new and the old secret (two ``v1`` values in
        ``Agilis-Signature``), so you can update your server without missing any.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Secret replaced.

        Raises:
            ApiError: E1: Invalid ``expires_in``. Invalid or missing API key, or a disabled account. Every bad key gets
                the same 401. E2: The key is not an Org Admin's or a Developer's. E3: Not found in this organisation and
                mode (HTTP 404). Rate limit exceeded (60 requests a minute per API key, or repeated invalid keys): wait
                for the number of seconds in Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            self._with_raw_response.roll_webhook_secret(endpoint_id, body=body, request_options=request_options)
        )

    def send_test_webhook(
        self,
        endpoint_id: str,
        *,
        body: WebhookEndpointsTestRequest | WebhookEndpointsTestRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WebhookEndpointsTestResponse:
        """Sends one sample event to the endpoint now, signed like any other, with ``"test": true`` in its body, and
        answers with the result. ``data.object`` is your organisation's latest Offer or Event in this mode, or ``null``
        if there is none. A test event is never retried and never counts towards the endpoint failing.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Sent. ``delivery.status`` is ``succeeded`` when your server answered 2xx within 10 seconds, otherwise
                ``failed`` with ``last_http_status`` or ``last_error``.

        Raises:
            ApiError: E1: Invalid ``type``. Invalid or missing API key, or a disabled account. Every bad key gets the
                same 401. E2: The key is not an Org Admin's or a Developer's. E3: Not found in this organisation and
                mode (HTTP 404). E2: The endpoint is turned off. Rate limit exceeded (60 requests a minute per API key,
                or repeated invalid keys): wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode |
                RawError``."""
        return unwrap(
            self._with_raw_response.send_test_webhook(endpoint_id, body=body, request_options=request_options)
        )

    def update_webhook_endpoint(
        self,
        endpoint_id: str,
        *,
        body: (
            WebhookEndpointsRequestUpdateWebhookEndpoint | WebhookEndpointsRequestUpdateWebhookEndpointDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WebhookEndpointsResponseWithId:
        """Changes an endpoint. Send only what changes. Turning an endpoint back on (``enabled``) clears its failing
        state; events that stopped being retried while it was off are not sent again unless you resend them. An endpoint
        that Agilis support turned off can only be turned back on by Agilis support.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Endpoint updated.

        Raises:
            ApiError: E1: Invalid input. The ``message`` says which. Invalid or missing API key, or a disabled account.
                Every bad key gets the same 401. E2: The key is not an Org Admin's or a Developer's. E3: Not found in
                this organisation and mode (HTTP 404). E2: Agilis support turned this endpoint off. Contact
                help@agilis.dating. Rate limit exceeded (60 requests a minute per API key, or repeated invalid keys):
                wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            self._with_raw_response.update_webhook_endpoint(endpoint_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> WebhooksApiWithRawResponse:
        return self._with_raw_response


class AsyncWebhooksApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWebhooksApiWithRawResponse(client, server, auth)

    async def create_webhook_endpoint(
        self,
        body: WebhookEndpointsRequest | WebhookEndpointsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WebhookEndpointsResponseCreateWebhookEndpoint:
        """Adds an endpoint that Agilis will send events to. **The response includes ``secret``, shown only this once:**
        store it safely and use it to check the ``Agilis-Signature`` header of every event. Up to 16 endpoints per mode.
        Org Admin and Developer API keys only; an Advertiser's key is refused (HTTP 403, ``E2``). Endpoints belong to
        the organisation and to your key's mode: a TEST key sees TEST endpoints only.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Endpoint created. It starts receiving events straight away.

        Raises:
            ApiError: E1: Invalid ``url``, ``enabled_events`` or ``description``. The ``message`` says which. Invalid or
                missing API key, or a disabled account. Every bad key gets the same 401. E2: The key is not an Org
                Admin's or a Developer's. E4: Your organisation already has 16 endpoints in this mode. Delete one first.
                Rate limit exceeded (60 requests a minute per API key, or repeated invalid keys): wait for the number of
                seconds in Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(await self._with_raw_response.create_webhook_endpoint(body, request_options=request_options))

    async def delete_webhook_endpoint(
        self, endpoint_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WebhookEndpointsResponseDeleteWebhookEndpoint:
        """Deletes an endpoint. Nothing more is sent to it, including retries already scheduled. This cannot be undone.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Endpoint deleted.

        Raises:
            ApiError: Invalid or missing API key, or a disabled account. Every bad key gets the same 401. E2: The key is
                not an Org Admin's or a Developer's. E3: Not found in this organisation and mode (HTTP 404). Rate limit
                exceeded (60 requests a minute per API key, or repeated invalid keys): wait for the number of seconds in
                Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_webhook_endpoint(endpoint_id, request_options=request_options)
        )

    async def get_webhook_endpoint(
        self, endpoint_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WebhookEndpointsResponseWithId:
        """One endpoint, without its secret. ``failing_since`` is when deliveries to it started failing (``null`` while
        they succeed); ``disabled_by`` is ``business`` when you turned it off, ``system`` when Agilis turned it off
        after 3 days of failures, or ``agilis`` when Agilis support did.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Endpoint returned.

        Raises:
            ApiError: Invalid or missing API key, or a disabled account. Every bad key gets the same 401. E2: The key is
                not an Org Admin's or a Developer's. E3: Not found in this organisation and mode (HTTP 404). Rate limit
                exceeded (60 requests a minute per API key, or repeated invalid keys): wait for the number of seconds in
                Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(await self._with_raw_response.get_webhook_endpoint(endpoint_id, request_options=request_options))

    async def get_webhook_event(
        self, webhook_event_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WebhookEventsResponseGetWebhookEvent:
        """One webhook event: what was sent, and each delivery's status, attempts and last result.

        Args:
            webhook_event_id: The webhook event id. Example: ``whevt_01JD2Y8B3C4D5E6F7G8H9J0K1M``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Event returned.

        Raises:
            ApiError: Invalid or missing API key, or a disabled account. Every bad key gets the same 401. E2: The key is
                not an Org Admin's or a Developer's. E3: Not found in this organisation and mode (HTTP 404). Rate limit
                exceeded (60 requests a minute per API key, or repeated invalid keys): wait for the number of seconds in
                Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            await self._with_raw_response.get_webhook_event(webhook_event_id, request_options=request_options)
        )

    async def list_webhook_endpoints(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WebhookEndpointsResponse:
        """Your organisation's webhook endpoints in your key's mode. The signing secret is never returned here: it is
        shown only when the endpoint is created and when its secret is rolled. Org Admin and Developer API keys only; an
        Advertiser's key is refused (HTTP 403, ``E2``). Endpoints belong to the organisation and to your key's mode: a
        TEST key sees TEST endpoints only.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Endpoints returned (up to 16).

        Raises:
            ApiError: Invalid or missing API key, or a disabled account. Every bad key gets the same 401. E2: The key is
                not an Org Admin's or a Developer's. Rate limit exceeded (60 requests a minute per API key, or repeated
                invalid keys): wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(await self._with_raw_response.list_webhook_endpoints(request_options=request_options))

    async def list_webhook_events(
        self,
        *,
        type_: TypeListWebhookEventsOrStr | None = None,
        delivery_success: bool | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WebhookEventsResponse:
        """Webhook events of the last 30 days in your key's mode, newest first, each with its deliveries to your
        endpoints. Use it to find events your server missed. Org Admin and Developer API keys only; an Advertiser's key
        is refused (HTTP 403, ``E2``). Endpoints belong to the organisation and to your key's mode: a TEST key sees TEST
        endpoints only.

        Args:
            type_: Only events of this type.
            delivery_success: ``false``: only events not yet delivered to every endpoint. ``true``: only events
                delivered everywhere.
            limit: Page size, 1 to 100. Default 20.
            cursor: The ``next_cursor`` of the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Events returned.

        Raises:
            ApiError: E1: Invalid filter, ``limit`` or ``cursor``. Invalid or missing API key, or a disabled account.
                Every bad key gets the same 401. E2: The key is not an Org Admin's or a Developer's. Rate limit exceeded
                (60 requests a minute per API key, or repeated invalid keys): wait for the number of seconds in
                Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            await self._with_raw_response.list_webhook_events(
                type_=type_,
                delivery_success=delivery_success,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    async def resend_webhook_event(
        self,
        webhook_event_id: str,
        *,
        body: WebhookEventsResendRequest | WebhookEventsResendRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WebhookEventsResendResponse:
        """Sends an event again now, exactly as first sent (same ``id``, so your server can recognise a repeat), to one
        endpoint or to every endpoint it went to. Events can be resent for 15 days. Endpoints that are turned off are
        skipped.

        Args:
            webhook_event_id: The webhook event id. Example: ``whevt_01JD2Y8B3C4D5E6F7G8H9J0K1M``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Sent. ``deliveries`` has each result.

        Raises:
            ApiError: Invalid or missing API key, or a disabled account. Every bad key gets the same 401. E2: The key is
                not an Org Admin's or a Developer's. E3: Not found in this organisation and mode (HTTP 404). E2: The
                event is more than 15 days old, is still being sent for the first time, or went to no endpoint (give
                ``endpoint_id``). Rate limit exceeded (60 requests a minute per API key, or repeated invalid keys): wait
                for the number of seconds in Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            await self._with_raw_response.resend_webhook_event(
                webhook_event_id, body=body, request_options=request_options
            ),
        )

    async def roll_webhook_secret(
        self,
        endpoint_id: str,
        *,
        body: WebhookEndpointsRollSecretRequest | WebhookEndpointsRollSecretRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WebhookEndpointsRollSecretResponse:
        """Replaces an endpoint's signing secret. **The new secret is in the response, shown only this once.** Until
        ``expires_in`` passes, every event is signed with both the new and the old secret (two ``v1`` values in
        ``Agilis-Signature``), so you can update your server without missing any.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Secret replaced.

        Raises:
            ApiError: E1: Invalid ``expires_in``. Invalid or missing API key, or a disabled account. Every bad key gets
                the same 401. E2: The key is not an Org Admin's or a Developer's. E3: Not found in this organisation and
                mode (HTTP 404). Rate limit exceeded (60 requests a minute per API key, or repeated invalid keys): wait
                for the number of seconds in Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            await self._with_raw_response.roll_webhook_secret(endpoint_id, body=body, request_options=request_options)
        )

    async def send_test_webhook(
        self,
        endpoint_id: str,
        *,
        body: WebhookEndpointsTestRequest | WebhookEndpointsTestRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WebhookEndpointsTestResponse:
        """Sends one sample event to the endpoint now, signed like any other, with ``"test": true`` in its body, and
        answers with the result. ``data.object`` is your organisation's latest Offer or Event in this mode, or ``null``
        if there is none. A test event is never retried and never counts towards the endpoint failing.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Sent. ``delivery.status`` is ``succeeded`` when your server answered 2xx within 10 seconds, otherwise
                ``failed`` with ``last_http_status`` or ``last_error``.

        Raises:
            ApiError: E1: Invalid ``type``. Invalid or missing API key, or a disabled account. Every bad key gets the
                same 401. E2: The key is not an Org Admin's or a Developer's. E3: Not found in this organisation and
                mode (HTTP 404). E2: The endpoint is turned off. Rate limit exceeded (60 requests a minute per API key,
                or repeated invalid keys): wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode |
                RawError``."""
        return unwrap(
            await self._with_raw_response.send_test_webhook(endpoint_id, body=body, request_options=request_options)
        )

    async def update_webhook_endpoint(
        self,
        endpoint_id: str,
        *,
        body: (
            WebhookEndpointsRequestUpdateWebhookEndpoint | WebhookEndpointsRequestUpdateWebhookEndpointDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WebhookEndpointsResponseWithId:
        """Changes an endpoint. Send only what changes. Turning an endpoint back on (``enabled``) clears its failing
        state; events that stopped being retried while it was off are not sent again unless you resend them. An endpoint
        that Agilis support turned off can only be turned back on by Agilis support.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            S1: Endpoint updated.

        Raises:
            ApiError: E1: Invalid input. The ``message`` says which. Invalid or missing API key, or a disabled account.
                Every bad key gets the same 401. E2: The key is not an Org Admin's or a Developer's. E3: Not found in
                this organisation and mode (HTTP 404). E2: Agilis support turned this endpoint off. Contact
                help@agilis.dating. Rate limit exceeded (60 requests a minute per API key, or repeated invalid keys):
                wait for the number of seconds in Retry-After. ``error`` is ``ReturnCode | RawError``."""
        return unwrap(
            await self._with_raw_response.update_webhook_endpoint(
                endpoint_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWebhooksApiWithRawResponse:
        return self._with_raw_response


class WebhooksApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_webhook_endpoint(
        self,
        body: WebhookEndpointsRequest | WebhookEndpointsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEndpointsResponseCreateWebhookEndpoint, CreateWebhookEndpointErrorBody]:
        """Adds an endpoint that Agilis will send events to. **The response includes ``secret``, shown only this once:**
        store it safely and use it to check the ``Agilis-Signature`` header of every event. Up to 16 endpoints per mode.
        Org Admin and Developer API keys only; an Advertiser's key is refused (HTTP 403, ``E2``). Endpoints belong to
        the organisation and to your key's mode: a TEST key sees TEST endpoints only.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/webhook-endpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhookEndpointsRequest | WebhookEndpointsRequestDict](body),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[WebhookEndpointsResponseCreateWebhookEndpoint],
            error_mapper=create_webhook_endpoint_error_mapper,
            request_options=request_options,
        )

    def delete_webhook_endpoint(
        self, endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WebhookEndpointsResponseDeleteWebhookEndpoint, DeleteWebhookEndpointErrorBody]:
        """Deletes an endpoint. Nothing more is sent to it, including retries already scheduled. This cannot be undone.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/webhook-endpoints/{endpoint_id}"),
            path_params=[param[str]("endpoint_id", endpoint_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[WebhookEndpointsResponseDeleteWebhookEndpoint],
            error_mapper=delete_webhook_endpoint_error_mapper,
            request_options=request_options,
        )

    def get_webhook_endpoint(
        self, endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WebhookEndpointsResponseWithId, GetWebhookEndpointErrorBody]:
        """One endpoint, without its secret. ``failing_since`` is when deliveries to it started failing (``null`` while
        they succeed); ``disabled_by`` is ``business`` when you turned it off, ``system`` when Agilis turned it off
        after 3 days of failures, or ``agilis`` when Agilis support did.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhook-endpoints/{endpoint_id}"),
            path_params=[param[str]("endpoint_id", endpoint_id)],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[WebhookEndpointsResponseWithId],
            error_mapper=get_webhook_endpoint_error_mapper,
            request_options=request_options,
        )

    def get_webhook_event(
        self, webhook_event_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WebhookEventsResponseGetWebhookEvent, GetWebhookEventErrorBody]:
        """One webhook event: what was sent, and each delivery's status, attempts and last result.

        Args:
            webhook_event_id: The webhook event id. Example: ``whevt_01JD2Y8B3C4D5E6F7G8H9J0K1M``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhook-events/{webhook_event_id}"),
            path_params=[param[str]("webhook_event_id", webhook_event_id)],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[WebhookEventsResponseGetWebhookEvent],
            error_mapper=get_webhook_event_error_mapper,
            request_options=request_options,
        )

    def list_webhook_endpoints(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WebhookEndpointsResponse, ListWebhookEndpointsErrorBody]:
        """Your organisation's webhook endpoints in your key's mode. The signing secret is never returned here: it is
        shown only when the endpoint is created and when its secret is rolled. Org Admin and Developer API keys only; an
        Advertiser's key is refused (HTTP 403, ``E2``). Endpoints belong to the organisation and to your key's mode: a
        TEST key sees TEST endpoints only.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhook-endpoints"),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[WebhookEndpointsResponse],
            error_mapper=list_webhook_endpoints_error_mapper,
            request_options=request_options,
        )

    def list_webhook_events(
        self,
        *,
        type_: TypeListWebhookEventsOrStr | None = None,
        delivery_success: bool | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEventsResponse, ListWebhookEventsErrorBody]:
        """Webhook events of the last 30 days in your key's mode, newest first, each with its deliveries to your
        endpoints. Use it to find events your server missed. Org Admin and Developer API keys only; an Advertiser's key
        is refused (HTTP 403, ``E2``). Endpoints belong to the organisation and to your key's mode: a TEST key sees TEST
        endpoints only.

        Args:
            type_: Only events of this type.
            delivery_success: ``false``: only events not yet delivered to every endpoint. ``true``: only events
                delivered everywhere.
            limit: Page size, 1 to 100. Default 20.
            cursor: The ``next_cursor`` of the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhook-events"),
            query_params=[
                param[TypeListWebhookEventsOrStr | None]("type", type_),
                param[bool | None]("delivery_success", delivery_success),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[WebhookEventsResponse],
            error_mapper=list_webhook_events_error_mapper,
            request_options=request_options,
        )

    def resend_webhook_event(
        self,
        webhook_event_id: str,
        *,
        body: WebhookEventsResendRequest | WebhookEventsResendRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEventsResendResponse, ResendWebhookEventErrorBody]:
        """Sends an event again now, exactly as first sent (same ``id``, so your server can recognise a repeat), to one
        endpoint or to every endpoint it went to. Events can be resent for 15 days. Endpoints that are turned off are
        skipped.

        Args:
            webhook_event_id: The webhook event id. Example: ``whevt_01JD2Y8B3C4D5E6F7G8H9J0K1M``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/webhook-events/{webhook_event_id}/resend"),
            path_params=[param[str]("webhook_event_id", webhook_event_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhookEventsResendRequest | WebhookEventsResendRequestDict | None](body),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[WebhookEventsResendResponse],
            error_mapper=resend_webhook_event_error_mapper,
            request_options=request_options,
        )

    def roll_webhook_secret(
        self,
        endpoint_id: str,
        *,
        body: WebhookEndpointsRollSecretRequest | WebhookEndpointsRollSecretRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEndpointsRollSecretResponse, RollWebhookSecretErrorBody]:
        """Replaces an endpoint's signing secret. **The new secret is in the response, shown only this once.** Until
        ``expires_in`` passes, every event is signed with both the new and the old secret (two ``v1`` values in
        ``Agilis-Signature``), so you can update your server without missing any.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/webhook-endpoints/{endpoint_id}/roll-secret"),
            path_params=[param[str]("endpoint_id", endpoint_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhookEndpointsRollSecretRequest | WebhookEndpointsRollSecretRequestDict | None](body),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[WebhookEndpointsRollSecretResponse],
            error_mapper=roll_webhook_secret_error_mapper,
            request_options=request_options,
        )

    def send_test_webhook(
        self,
        endpoint_id: str,
        *,
        body: WebhookEndpointsTestRequest | WebhookEndpointsTestRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEndpointsTestResponse, SendTestWebhookErrorBody]:
        """Sends one sample event to the endpoint now, signed like any other, with ``"test": true`` in its body, and
        answers with the result. ``data.object`` is your organisation's latest Offer or Event in this mode, or ``null``
        if there is none. A test event is never retried and never counts towards the endpoint failing.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/webhook-endpoints/{endpoint_id}/test"),
            path_params=[param[str]("endpoint_id", endpoint_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhookEndpointsTestRequest | WebhookEndpointsTestRequestDict | None](body),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[WebhookEndpointsTestResponse],
            error_mapper=send_test_webhook_error_mapper,
            request_options=request_options,
        )

    def update_webhook_endpoint(
        self,
        endpoint_id: str,
        *,
        body: (
            WebhookEndpointsRequestUpdateWebhookEndpoint | WebhookEndpointsRequestUpdateWebhookEndpointDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEndpointsResponseWithId, UpdateWebhookEndpointErrorBody]:
        """Changes an endpoint. Send only what changes. Turning an endpoint back on (``enabled``) clears its failing
        state; events that stopped being retried while it was off are not sent again unless you resend them. An endpoint
        that Agilis support turned off can only be turned back on by Agilis support.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/webhook-endpoints/{endpoint_id}"),
            path_params=[param[str]("endpoint_id", endpoint_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                WebhookEndpointsRequestUpdateWebhookEndpoint | WebhookEndpointsRequestUpdateWebhookEndpointDict | None
            ](body),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[WebhookEndpointsResponseWithId],
            error_mapper=update_webhook_endpoint_error_mapper,
            request_options=request_options,
        )


class AsyncWebhooksApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_webhook_endpoint(
        self,
        body: WebhookEndpointsRequest | WebhookEndpointsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEndpointsResponseCreateWebhookEndpoint, CreateWebhookEndpointErrorBody]:
        """Adds an endpoint that Agilis will send events to. **The response includes ``secret``, shown only this once:**
        store it safely and use it to check the ``Agilis-Signature`` header of every event. Up to 16 endpoints per mode.
        Org Admin and Developer API keys only; an Advertiser's key is refused (HTTP 403, ``E2``). Endpoints belong to
        the organisation and to your key's mode: a TEST key sees TEST endpoints only.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/webhook-endpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhookEndpointsRequest | WebhookEndpointsRequestDict](body),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[WebhookEndpointsResponseCreateWebhookEndpoint],
            error_mapper=create_webhook_endpoint_error_mapper,
            request_options=request_options,
        )

    async def delete_webhook_endpoint(
        self, endpoint_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WebhookEndpointsResponseDeleteWebhookEndpoint, DeleteWebhookEndpointErrorBody]:
        """Deletes an endpoint. Nothing more is sent to it, including retries already scheduled. This cannot be undone.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/webhook-endpoints/{endpoint_id}"),
            path_params=[param[str]("endpoint_id", endpoint_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[WebhookEndpointsResponseDeleteWebhookEndpoint],
            error_mapper=delete_webhook_endpoint_error_mapper,
            request_options=request_options,
        )

    async def get_webhook_endpoint(
        self, endpoint_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WebhookEndpointsResponseWithId, GetWebhookEndpointErrorBody]:
        """One endpoint, without its secret. ``failing_since`` is when deliveries to it started failing (``null`` while
        they succeed); ``disabled_by`` is ``business`` when you turned it off, ``system`` when Agilis turned it off
        after 3 days of failures, or ``agilis`` when Agilis support did.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhook-endpoints/{endpoint_id}"),
            path_params=[param[str]("endpoint_id", endpoint_id)],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[WebhookEndpointsResponseWithId],
            error_mapper=get_webhook_endpoint_error_mapper,
            request_options=request_options,
        )

    async def get_webhook_event(
        self, webhook_event_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WebhookEventsResponseGetWebhookEvent, GetWebhookEventErrorBody]:
        """One webhook event: what was sent, and each delivery's status, attempts and last result.

        Args:
            webhook_event_id: The webhook event id. Example: ``whevt_01JD2Y8B3C4D5E6F7G8H9J0K1M``
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhook-events/{webhook_event_id}"),
            path_params=[param[str]("webhook_event_id", webhook_event_id)],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[WebhookEventsResponseGetWebhookEvent],
            error_mapper=get_webhook_event_error_mapper,
            request_options=request_options,
        )

    async def list_webhook_endpoints(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WebhookEndpointsResponse, ListWebhookEndpointsErrorBody]:
        """Your organisation's webhook endpoints in your key's mode. The signing secret is never returned here: it is
        shown only when the endpoint is created and when its secret is rolled. Org Admin and Developer API keys only; an
        Advertiser's key is refused (HTTP 403, ``E2``). Endpoints belong to the organisation and to your key's mode: a
        TEST key sees TEST endpoints only.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhook-endpoints"),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[WebhookEndpointsResponse],
            error_mapper=list_webhook_endpoints_error_mapper,
            request_options=request_options,
        )

    async def list_webhook_events(
        self,
        *,
        type_: TypeListWebhookEventsOrStr | None = None,
        delivery_success: bool | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEventsResponse, ListWebhookEventsErrorBody]:
        """Webhook events of the last 30 days in your key's mode, newest first, each with its deliveries to your
        endpoints. Use it to find events your server missed. Org Admin and Developer API keys only; an Advertiser's key
        is refused (HTTP 403, ``E2``). Endpoints belong to the organisation and to your key's mode: a TEST key sees TEST
        endpoints only.

        Args:
            type_: Only events of this type.
            delivery_success: ``false``: only events not yet delivered to every endpoint. ``true``: only events
                delivered everywhere.
            limit: Page size, 1 to 100. Default 20.
            cursor: The ``next_cursor`` of the previous page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhook-events"),
            query_params=[
                param[TypeListWebhookEventsOrStr | None]("type", type_),
                param[bool | None]("delivery_success", delivery_success),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[WebhookEventsResponse],
            error_mapper=list_webhook_events_error_mapper,
            request_options=request_options,
        )

    async def resend_webhook_event(
        self,
        webhook_event_id: str,
        *,
        body: WebhookEventsResendRequest | WebhookEventsResendRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEventsResendResponse, ResendWebhookEventErrorBody]:
        """Sends an event again now, exactly as first sent (same ``id``, so your server can recognise a repeat), to one
        endpoint or to every endpoint it went to. Events can be resent for 15 days. Endpoints that are turned off are
        skipped.

        Args:
            webhook_event_id: The webhook event id. Example: ``whevt_01JD2Y8B3C4D5E6F7G8H9J0K1M``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/webhook-events/{webhook_event_id}/resend"),
            path_params=[param[str]("webhook_event_id", webhook_event_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhookEventsResendRequest | WebhookEventsResendRequestDict | None](body),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[WebhookEventsResendResponse],
            error_mapper=resend_webhook_event_error_mapper,
            request_options=request_options,
        )

    async def roll_webhook_secret(
        self,
        endpoint_id: str,
        *,
        body: WebhookEndpointsRollSecretRequest | WebhookEndpointsRollSecretRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEndpointsRollSecretResponse, RollWebhookSecretErrorBody]:
        """Replaces an endpoint's signing secret. **The new secret is in the response, shown only this once.** Until
        ``expires_in`` passes, every event is signed with both the new and the old secret (two ``v1`` values in
        ``Agilis-Signature``), so you can update your server without missing any.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/webhook-endpoints/{endpoint_id}/roll-secret"),
            path_params=[param[str]("endpoint_id", endpoint_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhookEndpointsRollSecretRequest | WebhookEndpointsRollSecretRequestDict | None](body),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[WebhookEndpointsRollSecretResponse],
            error_mapper=roll_webhook_secret_error_mapper,
            request_options=request_options,
        )

    async def send_test_webhook(
        self,
        endpoint_id: str,
        *,
        body: WebhookEndpointsTestRequest | WebhookEndpointsTestRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEndpointsTestResponse, SendTestWebhookErrorBody]:
        """Sends one sample event to the endpoint now, signed like any other, with ``"test": true`` in its body, and
        answers with the result. ``data.object`` is your organisation's latest Offer or Event in this mode, or ``null``
        if there is none. A test event is never retried and never counts towards the endpoint failing.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/webhook-endpoints/{endpoint_id}/test"),
            path_params=[param[str]("endpoint_id", endpoint_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhookEndpointsTestRequest | WebhookEndpointsTestRequestDict | None](body),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[WebhookEndpointsTestResponse],
            error_mapper=send_test_webhook_error_mapper,
            request_options=request_options,
        )

    async def update_webhook_endpoint(
        self,
        endpoint_id: str,
        *,
        body: (
            WebhookEndpointsRequestUpdateWebhookEndpoint | WebhookEndpointsRequestUpdateWebhookEndpointDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEndpointsResponseWithId, UpdateWebhookEndpointErrorBody]:
        """Changes an endpoint. Send only what changes. Turning an endpoint back on (``enabled``) clears its failing
        state; events that stopped being retried while it was off are not sent again unless you resend them. An endpoint
        that Agilis support turned off can only be turned back on by Agilis support.

        Args:
            endpoint_id: The endpoint id. Example: ``we_01JD2X4Q7N8P9R0S1T2V3W4X5Y``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/webhook-endpoints/{endpoint_id}"),
            path_params=[param[str]("endpoint_id", endpoint_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                WebhookEndpointsRequestUpdateWebhookEndpoint | WebhookEndpointsRequestUpdateWebhookEndpointDict | None
            ](body),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[WebhookEndpointsResponseWithId],
            error_mapper=update_webhook_endpoint_error_mapper,
            request_options=request_options,
        )
