# Webhooks

> Source: [parse_webhook_event](agilis_dating/webhooks/events.py)

## Usage

```python
from agilis_dating import Unknown, WebhookRequest
from agilis_dating.webhooks import parse_webhook_event

webhook_request = WebhookRequest(body=request_body, headers=request_headers)

payload = parse_webhook_event(webhook_request)

match payload:
    case Unknown():
        ...  # A body no payload model accepts: payload.root carries it
    case _:
        ...  # TODO: Handle 'payload' of type AgilisDatingEventPayload
```

## Forward compatibility

The API names no event type, so the body's shape is the only signal: `parse_webhook_event` returns `AgilisDatingEventPayload`: the body decoded as the first of `OfferCreatedRequest`, `OfferPaymentSucceededRequest`, `OfferPaymentFailedRequest`, `OfferStartedRequest`, `OfferPausedRequest`, `OfferResumedRequest`, `OfferEndedRequest`, `OfferDeletedRequest`, `OfferDisabledRequest`, `OfferEnabledRequest`, `EventPublishedRequest`, `EventUpdatedRequest`, `EventRescheduledRequest`, `EventCancelledRequest`, `EventDeletedRequest`, `EventEndedRequest`, `BalanceToppedUpRequest`, `BalanceLowRequest`, `InvoiceCreatedRequest`, `TermsVersionIssuedRequest`, tried in that order, that accepts it, or an `Unknown` keeping the body as it arrived when none does. A new event whose body fits a known model parses as that model.

A body that is not JSON, or is `null`, is a `ValueError`.

<details>
<summary><code>offerCreatedWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An Offer was created: paid from your balance at once, or awaiting a card payment.

Sent as an HTTPS POST to each of your endpoints that listens for `offer.created` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[OfferCreatedRequest](agilis_dating/models/offer_created_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>offerPaymentSucceededWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The card payment for an Offer created with payment_method E completed.

Sent as an HTTPS POST to each of your endpoints that listens for `offer.payment_succeeded` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[OfferPaymentSucceededRequest](agilis_dating/models/offer_payment_succeeded_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>offerPaymentFailedWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The card payment for an Offer was declined or failed, or its payment link expired. The Offer stays Awaiting Payment.

Sent as an HTTPS POST to each of your endpoints that listens for `offer.payment_failed` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[OfferPaymentFailedRequest](agilis_dating/models/offer_payment_failed_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>offerStartedWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An Offer became visible to members: at once, or at its scheduled start.

Sent as an HTTPS POST to each of your endpoints that listens for `offer.started` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[OfferStartedRequest](agilis_dating/models/offer_started_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>offerPausedWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An Offer was paused, by your organisation or by Agilis.

Sent as an HTTPS POST to each of your endpoints that listens for `offer.paused` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[OfferPausedRequest](agilis_dating/models/offer_paused_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>offerResumedWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A paused Offer was resumed.

Sent as an HTTPS POST to each of your endpoints that listens for `offer.resumed` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[OfferResumedRequest](agilis_dating/models/offer_resumed_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>offerEndedWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An Offer's time is up. Any unused time is credited to your balance.

Sent as an HTTPS POST to each of your endpoints that listens for `offer.ended` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[OfferEndedRequest](agilis_dating/models/offer_ended_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>offerDeletedWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An Offer was deleted. Any unused time is credited to your balance.

Sent as an HTTPS POST to each of your endpoints that listens for `offer.deleted` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[OfferDeletedRequest](agilis_dating/models/offer_deleted_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>offerDisabledWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Agilis took an Offer off members' feeds. Your Org Admins are told why by email.

Sent as an HTTPS POST to each of your endpoints that listens for `offer.disabled` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[OfferDisabledRequest](agilis_dating/models/offer_disabled_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>offerEnabledWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Agilis put a disabled Offer back on members' feeds.

Sent as an HTTPS POST to each of your endpoints that listens for `offer.enabled` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[OfferEnabledRequest](agilis_dating/models/offer_enabled_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>eventPublishedWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An Event was published.

Sent as an HTTPS POST to each of your endpoints that listens for `event.published` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[EventPublishedRequest](agilis_dating/models/event_published_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>eventUpdatedWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An Event's details, image or crop changed.

Sent as an HTTPS POST to each of your endpoints that listens for `event.updated` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[EventUpdatedRequest](agilis_dating/models/event_updated_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>eventRescheduledWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An Event moved to new dates.

Sent as an HTTPS POST to each of your endpoints that listens for `event.rescheduled` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[EventRescheduledRequest](agilis_dating/models/event_rescheduled_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>eventCancelledWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An Event was cancelled.

Sent as an HTTPS POST to each of your endpoints that listens for `event.cancelled` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[EventCancelledRequest](agilis_dating/models/event_cancelled_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>eventDeletedWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An Event was deleted.

Sent as an HTTPS POST to each of your endpoints that listens for `event.deleted` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[EventDeletedRequest](agilis_dating/models/event_deleted_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>eventEndedWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An Event's end time passed.

Sent as an HTTPS POST to each of your endpoints that listens for `event.ended` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[EventEndedRequest](agilis_dating/models/event_ended_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>balanceToppedUpWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A top-up was credited to your balance.

Sent as an HTTPS POST to each of your endpoints that listens for `balance.topped_up` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[BalanceToppedUpRequest](agilis_dating/models/balance_topped_up_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>balanceLowWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Your Organisation balance (everyone's balances added together) fell below the low balance alert amount an Org Admin set in Settings. Sent once until the balance is back at or above that amount.

Sent as an HTTPS POST to each of your endpoints that listens for `balance.low` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[BalanceLowRequest](agilis_dating/models/balance_low_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>invoiceCreatedWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An invoice was issued: for an Offer, an Event or a top-up.

Sent as an HTTPS POST to each of your endpoints that listens for `invoice.created` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[InvoiceCreatedRequest](agilis_dating/models/invoice_created_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>termsVersionIssuedWebhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Agilis issued a new version of the Advertising Terms. An Org Admin must accept it before your organisation can create Offers or publish Events again, through the API too.

Sent as an HTTPS POST to each of your endpoints that listens for `terms.version_issued` (or `*`). Verify the `Agilis-Signature` header before trusting the body, and answer with any 2xx within 10 seconds. Ignore an `id` you have already handled: retries and resends repeat it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[TermsVersionIssuedRequest](agilis_dating/models/terms_version_issued_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

