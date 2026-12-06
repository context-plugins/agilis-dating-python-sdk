# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AgilisDatingClient](agilis_dating/client.py)

## Events

> Source: [Events](agilis_dating/apis/events.py)

<details>
<summary><code>def cancel_event(event_id: int, *, dry_run: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EventsCancelResponse, CancelEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a published event. **Irreversible, and the listing fee is not refunded.** Within a few minutes the app marks it cancelled and every open or accepted invitation to it is cancelled. **You are responsible for informing everyone who booked through your own booking system**; Agilis may notify its members but does not guarantee it. Please cancel rather than leaving a listing up for an event that is not running, so nobody turns up to a closed door. No request body.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.cancel_event(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventsCancelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelEventErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.cancel_event(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventsCancelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_id</code> | <code>int</code> | Path parameter. Example: `3104` |
| <code>dry_run</code> | <code>bool \| None</code> | Optional. `true` checks that the event can be cancelled and answers `dry_run: true`. Nothing changes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[EventsCancelResponse](agilis_dating/models/events_cancel_response.py), [CancelEventErrorBody](agilis_dating/errors/cancel_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EventsCancelResponse](agilis_dating/models/events_cancel_response.py)</code> -- S1: Event cancelled. The listing fee is not refunded.

E2: The event has already ended or been cancelled.

**On `Failure`**: `error` is <code>[CancelEventErrorBody](agilis_dating/errors/cancel_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_event(event_id: int, *, dry_run: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EventsResponseDeleteEvent, DeleteEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes an event that no member has interacted with yet, for example one published by mistake. Once any member has marked themselves as going, invited someone, or opened your booking page, the event can no longer be deleted: cancel it instead, so those members are told. Deleting does not return the listing fee.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.delete_event(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventsResponseDeleteEvent
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.delete_event(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventsResponseDeleteEvent
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_id</code> | <code>int</code> | Path parameter. Example: `3104` |
| <code>dry_run</code> | <code>bool \| None</code> | Optional. `true` checks that the event can be deleted and answers `dry_run: true` (or `E5` if members have interacted). Nothing changes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[EventsResponseDeleteEvent](agilis_dating/models/events_response_delete_event.py), [DeleteEventErrorBody](agilis_dating/errors/delete_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EventsResponseDeleteEvent](agilis_dating/models/events_response_delete_event.py)</code> -- S1: Event deleted.

E5: Members have already interacted with this event. Use `POST /events/{event_id}/cancel`.

**On `Failure`**: `error` is <code>[DeleteEventErrorBody](agilis_dating/errors/delete_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def edit_event(event_id: int, *, title: str | None = None, description: str | None = None, url: str | None = None, advertised_name: str | None = None, venue_name: str | None = None, address: str | None = None, city: str | None = None, country_code: str | None = None, location: str | None = None, price_min: str | None = None, price_max: str | None = None, currency: str | None = None, image: FileInput | None = None, preview_token: str | None = None, source_event_id: str | None = None, crop_x: int | None = None, crop_y: int | None = None, crop_w: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EventsResponseEditEvent, EditEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes a published event, **free of charge**. Send only the fields to change. Editable: title, description, booking page, ticket price, venue and image. **Not dates** — use Reschedule. A wording change re-determines the category, which the response returns; preview first if you want to see it. A new image goes through the same checks as on publish and is stored at new URLs (invitations already sent keep the picture they were sent with). Members see the change within a few minutes. When uploading a file, send the request as `POST` with the header `X-HTTP-Method-Override: PATCH`, because file uploads need a POST body. **You remain responsible for telling everyone who booked through your own booking system** about any change; Agilis may notify its members but does not guarantee it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.edit_event(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventsResponseEditEvent
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EditEventErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.edit_event(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventsResponseEditEvent
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EditEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_id</code> | <code>int</code> | Path parameter. Example: `3104` |
| <code>title</code> | <code>str \| None</code> | Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send `advertised_name` empty to go back to your trading name. Changing only the name does not change the category and notifies nobody.<br>**Default**: <code>None</code> |
| <code>description</code> | <code>str \| None</code> | Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send `advertised_name` empty to go back to your trading name. Changing only the name does not change the category and notifies nobody.<br>**Default**: <code>None</code> |
| <code>url</code> | <code>str \| None</code> | Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send `advertised_name` empty to go back to your trading name. Changing only the name does not change the category and notifies nobody.<br>**Default**: <code>None</code> |
| <code>advertised_name</code> | <code>str \| None</code> | Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send `advertised_name` empty to go back to your trading name. Changing only the name does not change the category and notifies nobody.<br>**Default**: <code>None</code> |
| <code>venue_name</code> | <code>str \| None</code> | Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send `advertised_name` empty to go back to your trading name. Changing only the name does not change the category and notifies nobody.<br>**Default**: <code>None</code> |
| <code>address</code> | <code>str \| None</code> | Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send `advertised_name` empty to go back to your trading name. Changing only the name does not change the category and notifies nobody.<br>**Default**: <code>None</code> |
| <code>city</code> | <code>str \| None</code> | Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send `advertised_name` empty to go back to your trading name. Changing only the name does not change the category and notifies nobody.<br>**Default**: <code>None</code> |
| <code>country_code</code> | <code>str \| None</code> | Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send `advertised_name` empty to go back to your trading name. Changing only the name does not change the category and notifies nobody.<br>**Default**: <code>None</code> |
| <code>location</code> | <code>str \| None</code> | Same rules as on publish. Changing the venue tells members who are going that the venue changed. Send `advertised_name` empty to go back to your trading name. Changing only the name does not change the category and notifies nobody.<br>**Default**: <code>None</code> |
| <code>price_min</code> | <code>str \| None</code> | A price change must send all three (all blank to show no price).<br>**Default**: <code>None</code> |
| <code>price_max</code> | <code>str \| None</code> | A price change must send all three (all blank to show no price).<br>**Default**: <code>None</code> |
| <code>currency</code> | <code>str \| None</code> | A price change must send all three (all blank to show no price).<br>**Default**: <code>None</code> |
| <code>image</code> | <code>FileInput \| None</code> | A replacement picture. Same rules as on publish; moderated.<br>**Default**: <code>None</code> |
| <code>preview_token</code> | <code>str \| None</code> | Alternatives to `image`, as on publish.<br>**Default**: <code>None</code> |
| <code>source_event_id</code> | <code>str \| None</code> | Alternatives to `image`, as on publish.<br>**Default**: <code>None</code> |
| <code>crop_x</code> | <code>int \| None</code> | On its own: re-frame the existing image from the stored original, with no re-upload. With `image`: the area of the new picture.<br>**Default**: <code>None</code> |
| <code>crop_y</code> | <code>int \| None</code> | On its own: re-frame the existing image from the stored original, with no re-upload. With `image`: the area of the new picture.<br>**Default**: <code>None</code> |
| <code>crop_w</code> | <code>int \| None</code> | On its own: re-frame the existing image from the stored original, with no re-upload. With `image`: the area of the new picture.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[EventsResponseEditEvent](agilis_dating/models/events_response_edit_event.py), [EditEventErrorBody](agilis_dating/errors/edit_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EventsResponseEditEvent](agilis_dating/models/events_response_edit_event.py)</code> -- S1: Event updated. `changed_fields` lists what changed; `category` is the category after the change; `venue_changed` says whether members will be told of a venue change.

E2: A new image failed content moderation (nothing changed), or the event has ended or been cancelled and cannot be edited.

**On `Failure`**: `error` is <code>[EditEventErrorBody](agilis_dating/errors/edit_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_event(event_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Event, GetEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

One event: the same fields as the list, plus what it cost (`listing_price`, `billing_currency`, `invoice_id`), whether you may change it (`can_manage`, `can_delete`), whether members have interacted with it, the stored image's size and crop (`image_master`), and its `history`: every action taken on it, by whom and when.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.get_event(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Event
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.get_event(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Event
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_id</code> | <code>int</code> | Path parameter. Example: `3104` |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[Event](agilis_dating/models/event.py), [GetEventErrorBody](agilis_dating/errors/get_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Event](agilis_dating/models/event.py)</code> -- Event returned.

**On `Failure`**: `error` is <code>[GetEventErrorBody](agilis_dating/errors/get_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_event_analytics(event_id: int, interval: IntervalOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EventsAnalyticsResponse, GetEventAnalyticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns engagement for one event over the requested interval. Figures are refreshed every few minutes; `as_of` says when, and is `null` until the first member interaction.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.get_event_analytics(1, Interval._24H)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventsAnalyticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventAnalyticsErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.get_event_analytics(1, Interval._24H)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventsAnalyticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventAnalyticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_id</code> | <code>int</code> | Path parameter. Example: `3104` |
| <code>interval</code> | <code>[IntervalOrStr](agilis_dating/models/enums/interval.py)</code> | One of `24h`, `7d`, `30d`, `60d`, `90d` or `all`. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[EventsAnalyticsResponse](agilis_dating/models/events_analytics_response.py), [GetEventAnalyticsErrorBody](agilis_dating/errors/get_event_analytics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EventsAnalyticsResponse](agilis_dating/models/events_analytics_response.py)</code> -- Analytics returned successfully.

**On `Failure`**: `error` is <code>[GetEventAnalyticsErrorBody](agilis_dating/errors/get_event_analytics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| 500 | <code>[RawError](agilis_dating/core/results.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_event_config(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EventConfigResponse, GetEventConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

What publishing costs, your own balance (the API key owner's, which pays for what you publish) and the Organisation total, whether LIVE publishing is open, the accepted currencies and the image limits. Useful before a publish, or to show the fee in your own system. `listing_fee` is £10 converted at the day's European Central Bank reference rate into your organisation's billing currency (`currency`); `exchange_rate_per_gbp` is the rate used and `exchange_rate_date` its date (`1` and `null` for GBP). All three are `null` when your billing currency cannot be billed right now (see `E6` on Publish Event). `environment` is your API key's mode (`TEST` or `LIVE`), and `balance` and `organisation_balance` are the balances for that mode: **TEST and LIVE balances are separate**, so a TEST key never shows the LIVE balance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.get_event_config()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventConfigResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventConfigErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.get_event_config()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventConfigResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[EventConfigResponse](agilis_dating/models/event_config_response.py), [GetEventConfigErrorBody](agilis_dating/errors/get_event_config_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EventConfigResponse](agilis_dating/models/event_config_response.py)</code> -- Returned successfully.

**On `Failure`**: `error` is <code>[GetEventConfigErrorBody](agilis_dating/errors/get_event_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_event_categories(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EventCategoriesResponse, ListEventCategoriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the Agilis event categories, **for display**: for example to label an event in your own system with the category the API chose for it. It is not an input. The category of an event is determined from its title, description and venue name (see [Preview Event](https://www.agilis.dating/api-doc#previewEventSectionid)). Names are returned in the language of your `Accept-Language` header, falling back to English.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.list_event_categories()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventCategoriesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventCategoriesErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.list_event_categories()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventCategoriesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventCategoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[EventCategoriesResponse](agilis_dating/models/event_categories_response.py), [ListEventCategoriesErrorBody](agilis_dating/errors/list_event_categories_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EventCategoriesResponse](agilis_dating/models/event_categories_response.py)</code> -- Categories returned successfully.

**On `Failure`**: `error` is <code>[ListEventCategoriesErrorBody](agilis_dating/errors/list_event_categories_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| 500 | <code>[RawError](agilis_dating/core/results.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_event_currencies(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EventCurrenciesResponse, ListEventCurrenciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The currency codes a ticket price may be quoted in: every currency with an exchange rate on file, which is what lets the app sort events by price across currencies. Use one of these for `currency` on publish and edit. This is the currency members see on the price pill; it has no effect on what you are charged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.list_event_currencies()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventCurrenciesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventCurrenciesErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.list_event_currencies()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventCurrenciesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventCurrenciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[EventCurrenciesResponse](agilis_dating/models/event_currencies_response.py), [ListEventCurrenciesErrorBody](agilis_dating/errors/list_event_currencies_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EventCurrenciesResponse](agilis_dating/models/event_currencies_response.py)</code> -- Currencies returned successfully.

**On `Failure`**: `error` is <code>[ListEventCurrenciesErrorBody](agilis_dating/errors/list_event_currencies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_events(environment: EnvironmentListEventsOrStr, *, limit: int | None = None, cursor: str | None = None, event_status: EventStatusOrStr | None = None, owner_user_id: int | None = None, created_after: RFC3339DateTime | None = None, created_before: RFC3339DateTime | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EventsResponseListEvents, ListEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns events, newest first, with cursor pagination in the same envelope as `GET /offers`. **Who sees what:** an organisation admin's key sees every event in the organisation, whoever created it; a developer's key sees the whole organisation's events read-only; an advertiser's key sees its own. `attendees` is always a **band** (`<10`, `10-25`, `26-50`, `50+`), never an exact number: member privacy comes first, and an exact count on a small event would let attendance be inferred.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.list_events(EnvironmentListEvents.TEST)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventsResponseListEvents
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventsErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.list_events(EnvironmentListEvents.TEST)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventsResponseListEvents
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>environment</code> | <code>[EnvironmentListEventsOrStr](agilis_dating/models/enums/environment_list_events.py)</code> | `test` or `live`. Case-insensitive. Must be your API key's own mode. |
| <code>limit</code> | <code>int \| None</code> | Between 1 and 100. Default `20`.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | The `next_cursor` from the previous page.<br>**Default**: <code>None</code> |
| <code>event_status</code> | <code>[EventStatusOrStr](agilis_dating/models/enums/event_status.py) \| None</code> | One of `upcoming`, `scheduled`, `rescheduled`, `cancelled` or `ended`.<br>**Default**: <code>None</code> |
| <code>owner_user_id</code> | <code>int \| None</code> | Organisation admins: only the events created by this user.<br>**Default**: <code>None</code> |
| <code>created_after</code> | <code>RFC3339DateTime \| None</code> | ISO 8601, UTC only.<br>**Default**: <code>None</code> |
| <code>created_before</code> | <code>RFC3339DateTime \| None</code> | ISO 8601, UTC only.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[EventsResponseListEvents](agilis_dating/models/events_response_list_events.py), [ListEventsErrorBody](agilis_dating/errors/list_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EventsResponseListEvents](agilis_dating/models/events_response_list_events.py)</code> -- Events returned successfully.

**On `Failure`**: `error` is <code>[ListEventsErrorBody](agilis_dating/errors/list_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| 500 | <code>[RawError](agilis_dating/core/results.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def preview_event(title: str, description: str, venue_name: str, address: str, city: str, country_code: str, location: list[float], starts_at: RFC3339DateTime, ends_at: RFC3339DateTime, url: str, environment: EnvironmentModelOrStr, *, advertised_name: str | None = None, price_min: float | None = None, price_max: float | None = None, currency: str | None = None, image: FileInput | None = None, crop_x: int | None = None, crop_y: int | None = None, crop_w: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EventsPreviewResponse, PreviewEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Shows you what `POST /events` would do, **without publishing or charging**: the category your wording will get, the fee and your balance, and — if you include an image — the processed picture with its 16:9 crop applied, plus a `preview_token` that `POST /events` accepts instead of the file, so the published image is byte-for-byte the one you saw. Same fields as `POST /events`; `image` and `payment_method` are optional and no `Idempotency-Key` is needed. A rejected image returns `E2` here, before any payment. **Rate-limited** per organisation (60 previews per hour): each preview costs an image check and a classification.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.preview_event(
    "some example string",
    "some example string",
    "some example string",
    "some example string",
    "some example string",
    "some example string",
    [1.5],
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    "https://example.com",
    EnvironmentModel.TEST,
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventsPreviewResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PreviewEventErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.preview_event(
    "some example string",
    "some example string",
    "some example string",
    "some example string",
    "some example string",
    "some example string",
    [1.5],
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    "https://example.com",
    EnvironmentModel.TEST,
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventsPreviewResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PreviewEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>title</code> | <code>str</code> | Up to 120 characters. |
| <code>description</code> | <code>str</code> | Up to 5,000 characters. |
| <code>venue_name</code> | <code>str</code> | Example: `Bar Salsa`. Read, with the title and description, to determine the category. |
| <code>address</code> | <code>str</code> | Street address of the venue. |
| <code>city</code> | <code>str</code> | Example: `London` |
| <code>country_code</code> | <code>str</code> | ISO 3166-1 alpha-2. Example: `GB` (not UK). |
| <code>location</code> | <code>list&#91;float&#93;</code> | Latitude first, then longitude, of the venue. Example: `51.5133`, `-0.1300`. **Coordinates are required and an address is not a substitute.** Every member sees how far the venue is from them, and that distance orders the list and drives the radius filter. `address` and `city` are shown to members but are never converted to coordinates on our side. |
| <code>starts_at</code> | <code>RFC3339DateTime</code> | ISO 8601, UTC only. Must be in the future and no more than 5 years ahead. Example: `2027-10-16T18:30:00Z` |
| <code>ends_at</code> | <code>RFC3339DateTime</code> | ISO 8601, UTC only. Must be after `starts_at`. |
| <code>url</code> | <code>str</code> | **Required.** The http(s) address of your own booking page. Members tap through to it to book; Agilis does not sell tickets. An event cannot be published without one. |
| <code>environment</code> | <code>[EnvironmentModelOrStr](agilis_dating/models/enums/environment_model.py)</code> | `TEST` or `LIVE`. Must be your API key's own mode (HTTP 403 otherwise). Decides whether `balance_after` subtracts the fee; `balance` is the balance for that mode. |
| <code>advertised_name</code> | <code>str \| None</code> | The business name members see as “Listed by …” instead of your trading name. Up to 100 characters; must not start with http://, https:// or www.; no HTML or line breaks. Omit or send empty to show your trading name. You must be authorised by the business you name.<br>**Default**: <code>None</code> |
| <code>price_min</code> | <code>float \| None</code> | Ticket price, shown to members. Omit both to show no price (such events sort after priced ones when members sort by price). Send `0` for both to mark the event as free. Send the same value twice for a single price.<br>**Default**: <code>None</code> |
| <code>price_max</code> | <code>float \| None</code> | Ticket price, shown to members. Omit both to show no price (such events sort after priced ones when members sort by price). Send `0` for both to mark the event as free. Send the same value twice for a single price.<br>**Default**: <code>None</code> |
| <code>currency</code> | <code>str \| None</code> | Currency of the ticket price, one of https://www.agilis.dating/api-doc#eventCurrenciesSectionid. Required whenever a price is supplied. It describes the ticket price only and has no effect on what you are charged.<br>**Default**: <code>None</code> |
| <code>image</code> | <code>FileInput \| None</code> | JPG or PNG, detected from the file's content (not its name), up to **10 MB**, at least **1280 × 720** pixels. Members see events at 16:9: the image is scaled to fill a 16:9 frame with its centre kept and the overflow trimmed (a *centred cover crop*), never stretched or letterboxed. Pass `crop[x]`, `crop[y]`, `crop[w]` to choose the area yourself. If the area would be below 1280 × 720 the image is rejected rather than enlarged. Every image is decoded and re-encoded (so only a fresh copy is stored, with EXIF data including GPS removed), content-moderated, and scanned. Use `POST /events/preview` to see the result before paying.<br>**Default**: <code>None</code> |
| <code>crop_x</code> | <code>int \| None</code> | With `image`: the top-left corner and width, in pixels of the uploaded image, of the 16:9 area to use. The height is derived. Minimum width 1280. Omit for the centred cover crop.<br>**Default**: <code>None</code> |
| <code>crop_y</code> | <code>int \| None</code> | With `image`: the top-left corner and width, in pixels of the uploaded image, of the 16:9 area to use. The height is derived. Minimum width 1280. Omit for the centred cover crop.<br>**Default**: <code>None</code> |
| <code>crop_w</code> | <code>int \| None</code> | With `image`: the top-left corner and width, in pixels of the uploaded image, of the 16:9 area to use. The height is derived. Minimum width 1280. Omit for the centred cover crop.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[EventsPreviewResponse](agilis_dating/models/events_preview_response.py), [PreviewEventErrorBody](agilis_dating/errors/preview_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EventsPreviewResponse](agilis_dating/models/events_preview_response.py)</code> -- S1: Preview returned. `category` is what publishing this wording will get; `image.preview_token` is single-use, bound to your organisation and valid for 24 hours (`expires_at`); `image.preview_url` is a short-lived signed link to the processed picture. `listing_fee` is in your billing currency (`currency`). If your billing currency cannot be billed right now, the preview still returns `S1`, with `listing_fee` `null` and `balance_sufficient` `false`, and publishing would return `E6`.

E2: The image failed content moderation.

**On `Failure`**: `error` is <code>[PreviewEventErrorBody](agilis_dating/errors/preview_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def publish_event(idempotency_key: str, title: str, description: str, venue_name: str, address: str, city: str, country_code: str, location: list[float], starts_at: RFC3339DateTime, ends_at: RFC3339DateTime, url: str, payment_method: PaymentMethodOrStr, environment: EnvironmentPublishEventOrStr, *, dry_run: bool | None = None, advertised_name: str | None = None, price_min: float | None = None, price_max: float | None = None, currency: str | None = None, image: FileInput | None = None, preview_token: str | None = None, source_event_id: int | None = None, crop_x: int | None = None, crop_y: int | None = None, crop_w: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EventsResponse, PublishEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Publishes one dated event. Sent as `multipart/form-data`. Publishing costs one flat price, deducted from your balance: **£10, converted into your organisation's billing currency at the day's European Central Bank reference rate**. The charge and the event are created together: if your balance is too low, nothing is created and nothing is charged. Listings are **non-refundable** once published, including if you later cancel. A recurring class is one event per date. **There is no `category_id`:** the category is determined from your title, description and venue name and returned in the response — preview it first if you want to see it before paying.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.publish_event(
    "some example string",
    "some example string",
    "some example string",
    "some example string",
    "some example string",
    "some example string",
    "some example string",
    [1.5],
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    "https://example.com",
    PaymentMethod.B,
    EnvironmentPublishEvent.TEST,
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublishEventErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.publish_event(
    "some example string",
    "some example string",
    "some example string",
    "some example string",
    "some example string",
    "some example string",
    "some example string",
    [1.5],
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    "https://example.com",
    PaymentMethod.B,
    EnvironmentPublishEvent.TEST,
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublishEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>idempotency_key</code> | <code>str</code> | A unique value per event, for example a UUID. Retrying with the same key and the same fields returns the original response and never charges twice. |
| <code>title</code> | <code>str</code> | Up to 120 characters. |
| <code>description</code> | <code>str</code> | Up to 5,000 characters. |
| <code>venue_name</code> | <code>str</code> | Example: `Bar Salsa`. Read, with the title and description, to determine the category. |
| <code>address</code> | <code>str</code> | Street address of the venue. |
| <code>city</code> | <code>str</code> | Example: `London` |
| <code>country_code</code> | <code>str</code> | ISO 3166-1 alpha-2. Example: `GB` (not UK). |
| <code>location</code> | <code>list&#91;float&#93;</code> | Latitude first, then longitude, of the venue. Example: `51.5133`, `-0.1300`. **Coordinates are required and an address is not a substitute.** Every member sees how far the venue is from them, and that distance orders the list and drives the radius filter. `address` and `city` are shown to members but are never converted to coordinates on our side. |
| <code>starts_at</code> | <code>RFC3339DateTime</code> | ISO 8601, UTC only. Must be in the future and no more than 5 years ahead. Example: `2027-10-16T18:30:00Z` |
| <code>ends_at</code> | <code>RFC3339DateTime</code> | ISO 8601, UTC only. Must be after `starts_at`. |
| <code>url</code> | <code>str</code> | **Required.** The http(s) address of your own booking page. Members tap through to it to book; Agilis does not sell tickets. An event cannot be published without one. |
| <code>payment_method</code> | <code>[PaymentMethodOrStr](agilis_dating/models/enums/payment_method.py)</code> | `B` — pay from your balance. Payment by Stripe link is not available for events. |
| <code>environment</code> | <code>[EnvironmentPublishEventOrStr](agilis_dating/models/enums/environment_publish_event.py)</code> | `TEST` or `LIVE`. Must be your API key's own mode: a `pk_live_` key publishes LIVE events only, a `pk_test_` key TEST events only (HTTP 403 otherwise). A TEST event is validated, classified and moderated in full, including the balance check against your TEST balance, but is never charged, never invoiced and never shown to members. |
| <code>dry_run</code> | <code>bool \| None</code> | Optional. `true` runs every check a real publish makes (the fields, LIVE availability, the Terms, the fee, the category, the image and its moderation, your balance and any spending limit) and gives the same answer, or the same refusal, that the publish would. On success it gives `listing_fee`, `amount_to_charge`, `category`, and `balance` and `balance_after` (your own balance before and after), marked `dry_run: true`. Nothing is created, stored or charged, and no `Idempotency-Key` is needed.<br>**Default**: <code>None</code> |
| <code>advertised_name</code> | <code>str \| None</code> | The business name members see as “Listed by …” instead of your trading name. Up to 100 characters; must not start with http://, https:// or www.; no HTML or line breaks. Omit or send empty to show your trading name. You must be authorised by the business you name.<br>**Default**: <code>None</code> |
| <code>price_min</code> | <code>float \| None</code> | Ticket price, shown to members. Omit both to show no price (such events sort after priced ones when members sort by price). Send `0` for both to mark the event as free. Send the same value twice for a single price.<br>**Default**: <code>None</code> |
| <code>price_max</code> | <code>float \| None</code> | Ticket price, shown to members. Omit both to show no price (such events sort after priced ones when members sort by price). Send `0` for both to mark the event as free. Send the same value twice for a single price.<br>**Default**: <code>None</code> |
| <code>currency</code> | <code>str \| None</code> | Currency of the ticket price, one of https://www.agilis.dating/api-doc#eventCurrenciesSectionid. Required whenever a price is supplied. It describes the ticket price only and has no effect on what you are charged.<br>**Default**: <code>None</code> |
| <code>image</code> | <code>FileInput \| None</code> | JPG or PNG, detected from the file's content (not its name), up to **10 MB**, at least **1280 × 720** pixels. Members see events at 16:9: the image is scaled to fill a 16:9 frame with its centre kept and the overflow trimmed (a *centred cover crop*), never stretched or letterboxed. Pass `crop[x]`, `crop[y]`, `crop[w]` to choose the area yourself. If the area would be below 1280 × 720 the image is rejected rather than enlarged. Every image is decoded and re-encoded (so only a fresh copy is stored, with EXIF data including GPS removed), content-moderated, and scanned. Use `POST /events/preview` to see the result before paying.<br>**Default**: <code>None</code> |
| <code>preview_token</code> | <code>str \| None</code> | From `POST /events/preview`. Publishes exactly the image you previewed, with the crop you saw. Single-use.<br>**Default**: <code>None</code> |
| <code>source_event_id</code> | <code>int \| None</code> | Reuse the image of one of your organisation's existing events, for example last week's class. The image is copied to the new event (not shared). Send `crop[]` on a later `PATCH` to re-frame it.<br>**Default**: <code>None</code> |
| <code>crop_x</code> | <code>int \| None</code> | With `image` only: the 16:9 area to use. See Preview Event.<br>**Default**: <code>None</code> |
| <code>crop_y</code> | <code>int \| None</code> | With `image` only: the 16:9 area to use. See Preview Event.<br>**Default**: <code>None</code> |
| <code>crop_w</code> | <code>int \| None</code> | With `image` only: the 16:9 area to use. See Preview Event.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[EventsResponse](agilis_dating/models/events_response.py), [PublishEventErrorBody](agilis_dating/errors/publish_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EventsResponse](agilis_dating/models/events_response.py)</code> -- S1: Event published. `amount_charged` and `currency` show what was taken from your balance, in your billing currency (0 for TEST); `category` is the category determined for it. A LIVE event appears in the app within a few minutes.

E2: The image failed content moderation. Nothing was charged. Retry with the same Idempotency-Key and a different image.

E3: Insufficient balance. Nothing was created. LIVE: top up in the Ad Portal. TEST: add free test funds with [POST /balance/test-funds](https://www.agilis.dating/api-doc#testFundsSection) (MCP: `add_test_funds`; no card, nothing charged). Then retry with the same Idempotency-Key. The TEST message says so: "Your Test balance is insufficient. Add free test funds with POST /balance/test-funds (MCP: add_test_funds) or in the Ad Portal under Balance, then try again." (see [Add Test Funds](https://www.agilis.dating/api-doc#testFundsSection)).

E17: LIVE only: this would go over one of your organisation's spending limits (for one listing, a day or a month, the organisation's or the API key owner's own). Nothing was created or charged. `limit` gives `applies_to` (`organisation` or `person`), `period` (`listing`, `day` or `month`), `amount`, `spent`, `price`, `currency`, `resets_at` (UTC, `null` for one listing) and `time_zone`. An Org Admin sets limits in the Ad Portal under Settings. A dry run returns the same.

**On `Failure`**: `error` is <code>[PublishEventErrorBody](agilis_dating/errors/publish_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reschedule_event(event_id: int, body: EventsRescheduleRequest | EventsRescheduleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EventsRescheduleResponse, RescheduleEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Moves a published event to a new date, at no charge. Within a few minutes the app shows the new date, and anyone who had accepted an invitation to the event is asked to confirm again, because nobody has agreed to the new date yet. **You are responsible for informing everyone who booked through your own booking system** of the change and the reason for it; Agilis may notify its members but does not guarantee it, and is not responsible for communication about your event. Use this rather than cancelling and publishing again.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.reschedule_event(
    1,
    EventsRescheduleRequest(
        starts_at=datetime(2027, 10, 23, 18, 30, 0, tzinfo=timezone.utc),
        ends_at=datetime(2027, 10, 23, 23, 0, 0, tzinfo=timezone.utc),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventsRescheduleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RescheduleEventErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.reschedule_event(
    1,
    EventsRescheduleRequest(
        starts_at=datetime(2027, 10, 23, 18, 30, 0, tzinfo=timezone.utc),
        ends_at=datetime(2027, 10, 23, 23, 0, 0, tzinfo=timezone.utc),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventsRescheduleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RescheduleEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_id</code> | <code>int</code> | Path parameter. Example: `3104` |
| <code>body</code> | <code>[EventsRescheduleRequest](agilis_dating/models/events_reschedule_request.py) \| [EventsRescheduleRequestDict](agilis_dating/models/events_reschedule_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[EventsRescheduleResponse](agilis_dating/models/events_reschedule_response.py), [RescheduleEventErrorBody](agilis_dating/errors/reschedule_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EventsRescheduleResponse](agilis_dating/models/events_reschedule_response.py)</code> -- S1: Event rescheduled.

E2: The event has already ended or been cancelled and cannot be amended.

**On `Failure`**: `error` is <code>[RescheduleEventErrorBody](agilis_dating/errors/reschedule_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Offers

> Source: [Offers](agilis_dating/apis/offers.py)

<details>
<summary><code>def add_test_funds(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BalanceTestFundsResponse, AddTestFundsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**TEST keys only.** Adds free test funds to your own TEST balance (the API key owner's) and to your organisation's, so you can create TEST offers and publish TEST events without a card. Nothing is charged, no invoice is raised, and a LIVE balance never changes. There is no request body and no limit on how often you call it.

**A fixed amount in your billing currency**, the same every time and never converted: GBP, EUR, USD and CHF **100**; CAD, AUD and NZD **200**; PLN and AED **500**; DKK, NOK and SEK **1,000**; MXN **2,000**. Any other billing currency: **100**.

A LIVE key is refused with HTTP 403 and nothing changes: LIVE balances are topped up in the Ad Portal. The addition is sent as a `balance.topped_up` webhook event in TEST mode, and is listed on the Ad Portal's API activity page.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.offers.with_raw_response.add_test_funds()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BalanceTestFundsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTestFundsErrorBody
```

**Async**

```python
result = await async_client.offers.with_raw_response.add_test_funds()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BalanceTestFundsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTestFundsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[BalanceTestFundsResponse](agilis_dating/models/balance_test_funds_response.py), [AddTestFundsErrorBody](agilis_dating/errors/add_test_funds_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BalanceTestFundsResponse](agilis_dating/models/balance_test_funds_response.py)</code> -- S1: Test funds added to your TEST balance. Nothing was charged.

**On `Failure`**: `error` is <code>[AddTestFundsErrorBody](agilis_dating/errors/add_test_funds_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| 500 | <code>[RawError](agilis_dating/core/results.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_offer(idempotency_key: str, category_id: int, title: str, description: str, push_notification_title: str, push_notification_message: str, url: str, image: FileInput, location: list[float], radius: int, start_datetime: RFC3339DateTime, expiry_datetime: RFC3339DateTime, payment_method: PaymentMethodAgilisAdvertisingRestApiOffersOrStr, environment: EnvironmentCreateOfferOrStr, *, dry_run: bool | None = None, terms_and_conditions: str | None = None, advertised_name: str | None = None, button_preset: ButtonPresetOrStr | None = None, button_text: str | None = None, gender: list[GenderAllOrStr] | None = None, interests: list[int] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[OffersResponse, CreateOfferErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new offer for the authenticated advertiser. The request is sent as `multipart/form-data` with the offer image supplied as a binary file stream. The image is checked by automated content moderation before the offer is created: if it fails, nothing is created and nothing is charged.

**Paying by Stripe link** (`payment_method=E`): the offer is created in **Awaiting Payment** and the response carries a `payment_url`. Stripe's `checkout.session.completed` webhook activates it: **Active** if its start has passed, **Scheduled** if not. An organisation registered in the UK pays VAT at 20% on top, as a separate line on the Stripe page. Stripe will not take a card payment below its minimum for the currency (for example £0.30, US$0.50 or €0.50): such an offer is refused with `E1`.

**Paying from balance** (`payment_method=B`): the offer's price is deducted at once, from the balance of the offer's own mode (TEST and LIVE balances are separate). Compare your balance with `estimated_cost` from the price estimate, never `price_estimate`.

There is no `currency` parameter: every offer is priced and charged in your organisation's billing currency, named in the response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.offers.with_raw_response.create_offer(
    "some example string",
    1,
    "some example string",
    "some example string",
    "some example string",
    "some example string",
    "https://example.com",
    Path("path/to/file.bin"),
    [1.5],
    1,
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    PaymentMethodAgilisAdvertisingRestApiOffers.E,
    EnvironmentCreateOffer.TEST,
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OffersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateOfferErrorBody
```

**Async**

```python
result = await async_client.offers.with_raw_response.create_offer(
    "some example string",
    1,
    "some example string",
    "some example string",
    "some example string",
    "some example string",
    "https://example.com",
    Path("path/to/file.bin"),
    [1.5],
    1,
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    PaymentMethodAgilisAdvertisingRestApiOffers.E,
    EnvironmentCreateOffer.TEST,
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OffersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateOfferErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>idempotency_key</code> | <code>str</code> | A unique value you generate per offer (for example a UUID v4). Replaying the same key safely retries the request without creating a duplicate offer or a second Stripe payment; the original response, including any `payment_url`, is returned verbatim. Missing: HTTP 400 / `E1`. |
| <code>category_id</code> | <code>int</code> | A valid category ID from the Category List API. Example: `1` |
| <code>title</code> | <code>str</code> | Up to 40 characters. Example: `"20% off summer sale"` |
| <code>description</code> | <code>str</code> | Up to 500 characters. Example: `"Discount valid through July"` |
| <code>push_notification_title</code> | <code>str</code> | The title of the notification sent to members who chose to get offer notifications, shown on their lock screen as you write it (it is not translated). 5 to 50 characters. Missing: `E10`; too short: `E11`; too long: `E12`; refused by content moderation: `E13`. Example: `"20% off this summer"` |
| <code>push_notification_message</code> | <code>str</code> | The notification's message, under the title. 5 to 150 characters; phones cut it at about 100, so keep it short. Same return codes as `push_notification_title`. Example: `"Show this at the till for 20% off everything until the end of July."` |
| <code>url</code> | <code>str</code> | Your offer page. Example: `"https://advertiseroffer.com"` |
| <code>image</code> | <code>FileInput</code> | JPG, PNG or GIF, maximum 5 MB, sent as a binary file stream. Recommended size: `1080x1080px` |
| <code>location</code> | <code>list&#91;float&#93;</code> | Latitude and longitude as two values. Example: `[51.5074, -0.1278]` |
| <code>radius</code> | <code>int</code> | Radius in miles, minimum 5, maximum 30. Example: `10` |
| <code>start_datetime</code> | <code>RFC3339DateTime</code> | ISO 8601, UTC. Now or later: a start more than 60 seconds before now (UTC) is refused with `E1`. Example: `"2027-07-10T08:00:00Z"` |
| <code>expiry_datetime</code> | <code>RFC3339DateTime</code> | ISO 8601, UTC; at least 60 seconds after `start_datetime`. Example: `"2027-07-12T20:30:00Z"` |
| <code>payment_method</code> | <code>[PaymentMethodAgilisAdvertisingRestApiOffersOrStr](agilis_dating/models/enums/payment_method_agilis_advertising_rest_api_offers.py)</code> | `E` = Stripe payment link by email; `B` = deduct from your own balance: the balance of the person who owns the API key, in the offer's mode (TEST and LIVE balances are separate). The Organisation balance in the Ad Portal is everyone's balances added together, not a shared wallet. For `E`, an organisation registered in the UK is charged VAT at 20% on top, as a separate line on the Stripe payment page. The offer's price and balance stay net of VAT. |
| <code>environment</code> | <code>[EnvironmentCreateOfferOrStr](agilis_dating/models/enums/environment_create_offer.py)</code> | `TEST` or `LIVE`, in capitals. Must be your API key's own mode: a `pk_live_` key creates LIVE offers only, a `pk_test_` key TEST offers only. |
| <code>dry_run</code> | <code>bool \| None</code> | Optional. `true` runs every check a real create makes, image moderation included, and gives the same answer, or the same refusal, that the create would. On success it says what the offer would cost and how it would be paid (`price`, `matching_members`, and `balance` and `balance_after`, your own balance before and after, or `card_amount`), marked `dry_run: true`. Nothing is created, stored or charged, and no `Idempotency-Key` is needed.<br>**Default**: <code>None</code> |
| <code>terms_and_conditions</code> | <code>str \| None</code> | Up to 500 characters. Example: `"Valid online only."`<br>**Default**: <code>None</code> |
| <code>advertised_name</code> | <code>str \| None</code> | The business name members see on the offer instead of your organisation's trading name — for example when an agency advertises for a client. Up to 100 characters; must not start with http://, https:// or www.; no HTML or line breaks. Omit or send empty to show your trading name. You must be authorised by the business you name. Invoices and analytics stay in your organisation's name. Example: `"Brighton Bakehouse"`<br>**Default**: <code>None</code> |
| <code>button_preset</code> | <code>[ButtonPresetOrStr](agilis_dating/models/enums/button_preset.py) \| None</code> | The words on the offer's button in the Agilis apps and web app: `claim_offer` (Claim Offer, the default when omitted or empty), `visit_website` (Visit our website), `install_app` (Install our app), `book_now` (Book now), `get_directions` (Get directions) or `custom` (your own words, in `button_text`). Ready-made texts are shown in each member's app language. Whatever the text, the button opens your `url`. Any other value: `E14`. Example: `"book_now"`<br>**Default**: <code>None</code> |
| <code>button_text</code> | <code>str \| None</code> | Your own button text: required when `button_preset` is `custom`, ignored otherwise. Plain text on one line, 1 to 20 characters after trimming, shown exactly as you write it in every language (it is not translated). Missing, empty, with a line break or with HTML: `E15`; over 20 characters: `E16`. Example: `"Show this at the bar"`<br>**Default**: <code>None</code> |
| <code>gender</code> | <code>list&#91;[GenderAllOrStr](agilis_dating/models/enums/gender_all.py)&#93; \| None</code> | Target specific genders. One or more of `Male`, `Female`, `Non-binary`, `All`. Omitting the field, or including `All`, reaches every gender. Narrowing this reduces the audience and therefore the price. Example: `["Male", "Female"]`<br>**Default**: <code>None</code> |
| <code>interests</code> | <code>list&#91;int&#93; \| None</code> | Target users by interest, using ids from `GET /interests`. A user matches if they share **any** of the interests supplied. Omitting the field applies no interest filter. Narrowing this reduces the audience and therefore the price. Example: `[3, 7]`<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[OffersResponse](agilis_dating/models/offers_response.py), [CreateOfferErrorBody](agilis_dating/errors/create_offer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[OffersResponse](agilis_dating/models/offers_response.py)</code> -- S1: Offer created: payment link issued (`E`), or Active/Scheduled if paid from balance (`B`).

E2: The image failed automated content moderation: nothing created. Choose a different image.

E3: Your balance (the API key owner's, in the offer's mode) is less than the offer's cost (`payment_method=B` only). LIVE: top up in the Ad Portal and retry. TEST: add free test funds with [POST /balance/test-funds](https://www.agilis.dating/api-doc#testFundsSection) (MCP: `add_test_funds`; no card, nothing charged) and retry. LIVE message: "Your balance is insufficient. Please top up and try again." TEST message: "Your Test balance is insufficient. Add free test funds with POST /balance/test-funds (MCP: add_test_funds) or in the Ad Portal under Balance, then try again." (see [Add Test Funds](https://www.agilis.dating/api-doc#testFundsSection)).

E17: LIVE only: this would go over one of your organisation's spending limits (for one listing, a day or a month, the organisation's or the API key owner's own). Nothing was created or charged. `limit` gives `applies_to` (`organisation` or `person`), `period` (`listing`, `day` or `month`), `amount`, `spent`, `price`, `currency`, `resets_at` (UTC, `null` for one listing) and `time_zone`. An Org Admin sets limits in the Ad Portal under Settings. A dry run returns the same.

**On `Failure`**: `error` is <code>[CreateOfferErrorBody](agilis_dating/errors/create_offer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 422, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| 500 | <code>[RawError](agilis_dating/core/results.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_offer(offer_id: int, *, dry_run: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[OffersResponseDeleteOffer, DeleteOfferErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an offer belonging to the authenticated account, in your API key's mode (an offer of the other mode is not found).

**Awaiting Payment:** the offer's Stripe payment page is closed first, so it can no longer be paid. If Stripe reports that the payment has just been completed, or the page cannot be closed, nothing is deleted (`E6`, `E7` below).

**Paid offers** (Active, Scheduled or Paused): the offer's Unused Time is credited to your balance in the offer's own mode. Unused Time is the part of the scheduled period in which the offer did not run: the time from the deletion to the scheduled end, plus any time it spent paused. An offer deleted before it starts is credited in full. The credit is net of VAT and goes to your balance, never back to a card.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.offers.with_raw_response.delete_offer(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OffersResponseDeleteOffer
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteOfferErrorBody
```

**Async**

```python
result = await async_client.offers.with_raw_response.delete_offer(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OffersResponseDeleteOffer
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteOfferErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>offer_id</code> | <code>int</code> | Path parameter. Example: `45` |
| <code>dry_run</code> | <code>bool \| None</code> | Optional. `true` answers with what deleting would do, including the Unused Time `refund` it would credit, marked `dry_run: true`. Nothing is deleted.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[OffersResponseDeleteOffer](agilis_dating/models/offers_response_delete_offer.py), [DeleteOfferErrorBody](agilis_dating/errors/delete_offer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[OffersResponseDeleteOffer](agilis_dating/models/offers_response_delete_offer.py)</code> -- S1: Offer deleted successfully.

**On `Failure`**: `error` is <code>[DeleteOfferErrorBody](agilis_dating/errors/delete_offer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 409, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| 503 | <code>[RawError](agilis_dating/core/results.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def estimate_offer_price(body: OffersPriceEstimateRequest | OffersPriceEstimateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[OffersPriceEstimateResponse, EstimateOfferPriceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Calculates what an offer will cost before it is created: its size in Ad Units (duration in hours × the number of Agilis users it would reach) and what those units cost in money. Only active, non-banned accounts are counted. Pass the same `gender` and `interests` values you intend to create the offer with, otherwise the estimate will be higher than the amount actually charged.

`price_estimate` is a number of **Ad Units**, not money. `estimated_cost` is the **money** the offer will cost, and is the figure to compare with your balance.

There is no `currency` parameter: the estimate is always in your organisation's billing currency, named in the response's `currency` field.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.offers.with_raw_response.estimate_offer_price(
    OffersPriceEstimateRequest(
        start_datetime=datetime(2027, 7, 10, 8, 0, 0, tzinfo=timezone.utc),
        end_datetime=datetime(2027, 7, 12, 20, 30, 0, tzinfo=timezone.utc),
        location=[51.5074, -0.1278],
        radius=10,
        gender=[GenderAll.MALE, GenderAll.FEMALE],
        interests=[3, 7],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OffersPriceEstimateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EstimateOfferPriceErrorBody
```

**Async**

```python
result = await async_client.offers.with_raw_response.estimate_offer_price(
    OffersPriceEstimateRequest(
        start_datetime=datetime(2027, 7, 10, 8, 0, 0, tzinfo=timezone.utc),
        end_datetime=datetime(2027, 7, 12, 20, 30, 0, tzinfo=timezone.utc),
        location=[51.5074, -0.1278],
        radius=10,
        gender=[GenderAll.MALE, GenderAll.FEMALE],
        interests=[3, 7],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OffersPriceEstimateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EstimateOfferPriceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OffersPriceEstimateRequest](agilis_dating/models/offers_price_estimate_request.py) \| [OffersPriceEstimateRequestDict](agilis_dating/models/offers_price_estimate_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[OffersPriceEstimateResponse](agilis_dating/models/offers_price_estimate_response.py), [EstimateOfferPriceErrorBody](agilis_dating/errors/estimate_offer_price_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[OffersPriceEstimateResponse](agilis_dating/models/offers_price_estimate_response.py)</code> -- S1: Estimate calculated successfully.

**On `Failure`**: `error` is <code>[EstimateOfferPriceErrorBody](agilis_dating/errors/estimate_offer_price_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_offer(offer_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Offer, GetOfferErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one offer, with the same fields as an item of `GET /offers`, in your API key's mode. An Org Admin's key can read any offer in the organisation; other keys read their own offers. Read only: offers cannot be edited.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.offers.with_raw_response.get_offer(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Offer
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOfferErrorBody
```

**Async**

```python
result = await async_client.offers.with_raw_response.get_offer(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Offer
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOfferErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>offer_id</code> | <code>int</code> | Path parameter. Example: `45` |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[Offer](agilis_dating/models/offer.py), [GetOfferErrorBody](agilis_dating/errors/get_offer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Offer](agilis_dating/models/offer.py)</code> -- Offer returned.

**On `Failure`**: `error` is <code>[GetOfferErrorBody](agilis_dating/errors/get_offer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| 500 | <code>[RawError](agilis_dating/core/results.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_offer_analytics(offer_id: int, interval: IntervalOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[OfferAnalytics, GetOfferAnalyticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns view and click metrics for a specific offer over the requested time interval: the totals, the same figures for each day, and who responded by age group and gender. The offer must belong to the account that owns the API key and be in the key's mode. These are the figures the Ad Portal's Analytics page shows. Agilis does not know whether a click led to a sale, a booking or a visit.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.offers.with_raw_response.get_offer_analytics(1, Interval._24H)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OfferAnalytics
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOfferAnalyticsErrorBody
```

**Async**

```python
result = await async_client.offers.with_raw_response.get_offer_analytics(1, Interval._24H)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OfferAnalytics
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOfferAnalyticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>offer_id</code> | <code>int</code> | Path parameter. Example: `45` |
| <code>interval</code> | <code>[IntervalOrStr](agilis_dating/models/enums/interval.py)</code> | One of `24h`, `7d`, `30d`, `60d`, `90d` or `all`. The period runs back from now: `7d` is the last 7 × 24 hours. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[OfferAnalytics](agilis_dating/models/offer_analytics.py), [GetOfferAnalyticsErrorBody](agilis_dating/errors/get_offer_analytics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[OfferAnalytics](agilis_dating/models/offer_analytics.py)</code> -- Analytics returned successfully.

**On `Failure`**: `error` is <code>[GetOfferAnalyticsErrorBody](agilis_dating/errors/get_offer_analytics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| 500 | <code>[RawError](agilis_dating/core/results.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_categories(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CategoriesResponse, ListCategoriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all active categories available to the organisation that owns the API key. It is typically called before creating an offer, because offer creation requires a valid category ID returned by this endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.offers.with_raw_response.list_categories()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CategoriesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCategoriesErrorBody
```

**Async**

```python
result = await async_client.offers.with_raw_response.list_categories()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CategoriesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCategoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[CategoriesResponse](agilis_dating/models/categories_response.py), [ListCategoriesErrorBody](agilis_dating/errors/list_categories_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CategoriesResponse](agilis_dating/models/categories_response.py)</code> -- Categories retrieved successfully.

**On `Failure`**: `error` is <code>[ListCategoriesErrorBody](agilis_dating/errors/list_categories_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| 500 | <code>[RawError](agilis_dating/core/results.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_interests(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[InterestsResponse, ListInterestsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the interests available for offer targeting. Call it before creating an offer if you intend to use the optional `interests` array, which restricts the offer to users who have selected at least one of the interests supplied.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.offers.with_raw_response.list_interests()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InterestsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInterestsErrorBody
```

**Async**

```python
result = await async_client.offers.with_raw_response.list_interests()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InterestsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInterestsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[InterestsResponse](agilis_dating/models/interests_response.py), [ListInterestsErrorBody](agilis_dating/errors/list_interests_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[InterestsResponse](agilis_dating/models/interests_response.py)</code> -- Interests retrieved successfully.

**On `Failure`**: `error` is <code>[ListInterestsErrorBody](agilis_dating/errors/list_interests_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| 500 | <code>[RawError](agilis_dating/core/results.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_offers(environment: EnvironmentListOffersOrStr, *, limit: int | None = None, cursor: str | None = None, offer_status: OfferStatusOrStr | None = None, created_after: RFC3339DateTime | None = None, created_before: RFC3339DateTime | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[OffersResponseListOffers, ListOffersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a **paginated** list of offers created by the authenticated advertiser for the requested environment, newest first. Offers whose image was rejected by content moderation are never created, so they are not returned, and deleted offers are excluded. Page through results with `limit` and `cursor`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.offers.with_raw_response.list_offers(EnvironmentListOffers.TEST)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OffersResponseListOffers
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOffersErrorBody
```

**Async**

```python
result = await async_client.offers.with_raw_response.list_offers(EnvironmentListOffers.TEST)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OffersResponseListOffers
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOffersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>environment</code> | <code>[EnvironmentListOffersOrStr](agilis_dating/models/enums/environment_list_offers.py)</code> | `test` or `live` (case-insensitive). Must be your API key's own mode. Example: `/offers?environment=test` |
| <code>limit</code> | <code>int \| None</code> | Page size. Default `20`, maximum `100`.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque token from the previous page's `next_cursor`. Omit for the first page.<br>**Default**: <code>None</code> |
| <code>offer_status</code> | <code>[OfferStatusOrStr](agilis_dating/models/enums/offer_status.py) \| None</code> | Lifecycle filter: `awaiting_payment`, `active`, `paused` or `ended` (case-insensitive).<br>**Default**: <code>None</code> |
| <code>created_after</code> | <code>RFC3339DateTime \| None</code> | ISO 8601, UTC. Offers created at or after this time.<br>**Default**: <code>None</code> |
| <code>created_before</code> | <code>RFC3339DateTime \| None</code> | ISO 8601, UTC. Offers created at or before this time.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[OffersResponseListOffers](agilis_dating/models/offers_response_list_offers.py), [ListOffersErrorBody](agilis_dating/errors/list_offers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[OffersResponseListOffers](agilis_dating/models/offers_response_list_offers.py)</code> -- Page returned (empty `data` array if none match).

**On `Failure`**: `error` is <code>[ListOffersErrorBody](agilis_dating/errors/list_offers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| 500 | <code>[RawError](agilis_dating/core/results.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def pause_offer(offer_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[OffersPauseResponse, PauseOfferErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Pauses a running offer. The offer must belong to the account that owns the API key and be in the key's mode (TEST or LIVE). Any other offer returns HTTP 401 with `E1`. Time spent paused is Unused Time: it is credited to your balance if you later delete the offer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.offers.with_raw_response.pause_offer(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OffersPauseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PauseOfferErrorBody
```

**Async**

```python
result = await async_client.offers.with_raw_response.pause_offer(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OffersPauseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PauseOfferErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>offer_id</code> | <code>int</code> | Path parameter. Example: `45` |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[OffersPauseResponse](agilis_dating/models/offers_pause_response.py), [PauseOfferErrorBody](agilis_dating/errors/pause_offer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[OffersPauseResponse](agilis_dating/models/offers_pause_response.py)</code> -- S1: Offer paused successfully.

E2: Offer has already ended.

E3: Offer is already paused.

E5: Offer is awaiting payment.

**On `Failure`**: `error` is <code>[PauseOfferErrorBody](agilis_dating/errors/pause_offer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resume_offer(offer_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[OffersResumeResponse, ResumeOfferErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resumes a paused offer. The offer must belong to the account that owns the API key and be in the key's mode. Any other offer returns HTTP 401 with `E1`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.offers.with_raw_response.resume_offer(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OffersResumeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResumeOfferErrorBody
```

**Async**

```python
result = await async_client.offers.with_raw_response.resume_offer(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OffersResumeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResumeOfferErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>offer_id</code> | <code>int</code> | Path parameter. Example: `45` |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[OffersResumeResponse](agilis_dating/models/offers_resume_response.py), [ResumeOfferErrorBody](agilis_dating/errors/resume_offer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[OffersResumeResponse](agilis_dating/models/offers_resume_response.py)</code> -- S2: Offer resumed successfully.

E2: Offer has already ended.

E4: Offer is already running.

E5: Offer is awaiting payment.

**On `Failure`**: `error` is <code>[ResumeOfferErrorBody](agilis_dating/errors/resume_offer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WebhooksApi

> Source: [WebhooksApi](agilis_dating/apis/webhooks_api.py)

<details>
<summary><code>def create_webhook_endpoint(body: WebhookEndpointsRequest | WebhookEndpointsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WebhookEndpointsResponseCreateWebhookEndpoint, CreateWebhookEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds an endpoint that Agilis will send events to. **The response includes `secret`, shown only this once:** store it safely and use it to check the `Agilis-Signature` header of every event. Up to 16 endpoints per mode. Org Admin and Developer API keys only; an Advertiser's key is refused (HTTP 403, `E2`). Endpoints belong to the organisation and to your key's mode: a TEST key sees TEST endpoints only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.create_webhook_endpoint(
    WebhookEndpointsRequest(
        url="https://hooks.example.com/agilis",
        enabled_events=[EnabledEvent.OFFER_STARTED, EnabledEvent.OFFER_ENDED, EnabledEvent.EVENT_PUBLISHED],
        description="Order system",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEndpointsResponseCreateWebhookEndpoint
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWebhookEndpointErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.create_webhook_endpoint(
    WebhookEndpointsRequest(
        url="https://hooks.example.com/agilis",
        enabled_events=[EnabledEvent.OFFER_STARTED, EnabledEvent.OFFER_ENDED, EnabledEvent.EVENT_PUBLISHED],
        description="Order system",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEndpointsResponseCreateWebhookEndpoint
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWebhookEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[WebhookEndpointsRequest](agilis_dating/models/webhook_endpoints_request.py) \| [WebhookEndpointsRequestDict](agilis_dating/models/webhook_endpoints_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[WebhookEndpointsResponseCreateWebhookEndpoint](agilis_dating/models/webhook_endpoints_response_create_webhook_endpoint.py), [CreateWebhookEndpointErrorBody](agilis_dating/errors/create_webhook_endpoint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WebhookEndpointsResponseCreateWebhookEndpoint](agilis_dating/models/webhook_endpoints_response_create_webhook_endpoint.py)</code> -- S1: Endpoint created. It starts receiving events straight away.

**On `Failure`**: `error` is <code>[CreateWebhookEndpointErrorBody](agilis_dating/errors/create_webhook_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_webhook_endpoint(endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WebhookEndpointsResponseDeleteWebhookEndpoint, DeleteWebhookEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an endpoint. Nothing more is sent to it, including retries already scheduled. This cannot be undone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.delete_webhook_endpoint("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEndpointsResponseDeleteWebhookEndpoint
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWebhookEndpointErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.delete_webhook_endpoint("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEndpointsResponseDeleteWebhookEndpoint
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWebhookEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>endpoint_id</code> | <code>str</code> | The endpoint id. Example: `we_01JD2X4Q7N8P9R0S1T2V3W4X5Y` |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[WebhookEndpointsResponseDeleteWebhookEndpoint](agilis_dating/models/webhook_endpoints_response_delete_webhook_endpoint.py), [DeleteWebhookEndpointErrorBody](agilis_dating/errors/delete_webhook_endpoint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WebhookEndpointsResponseDeleteWebhookEndpoint](agilis_dating/models/webhook_endpoints_response_delete_webhook_endpoint.py)</code> -- S1: Endpoint deleted.

**On `Failure`**: `error` is <code>[DeleteWebhookEndpointErrorBody](agilis_dating/errors/delete_webhook_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_webhook_endpoint(endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WebhookEndpointsResponseWithId, GetWebhookEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

One endpoint, without its secret. `failing_since` is when deliveries to it started failing (`null` while they succeed); `disabled_by` is `business` when you turned it off, `system` when Agilis turned it off after 3 days of failures, or `agilis` when Agilis support did.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.get_webhook_endpoint("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEndpointsResponseWithId
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebhookEndpointErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.get_webhook_endpoint("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEndpointsResponseWithId
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebhookEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>endpoint_id</code> | <code>str</code> | The endpoint id. Example: `we_01JD2X4Q7N8P9R0S1T2V3W4X5Y` |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[WebhookEndpointsResponseWithId](agilis_dating/models/webhook_endpoints_response_with_id.py), [GetWebhookEndpointErrorBody](agilis_dating/errors/get_webhook_endpoint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WebhookEndpointsResponseWithId](agilis_dating/models/webhook_endpoints_response_with_id.py)</code> -- S1: Endpoint returned.

**On `Failure`**: `error` is <code>[GetWebhookEndpointErrorBody](agilis_dating/errors/get_webhook_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_webhook_event(webhook_event_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WebhookEventsResponseGetWebhookEvent, GetWebhookEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

One webhook event: what was sent, and each delivery's status, attempts and last result.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.get_webhook_event("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEventsResponseGetWebhookEvent
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebhookEventErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.get_webhook_event("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEventsResponseGetWebhookEvent
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebhookEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>webhook_event_id</code> | <code>str</code> | The webhook event id. Example: `whevt_01JD2Y8B3C4D5E6F7G8H9J0K1M` |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[WebhookEventsResponseGetWebhookEvent](agilis_dating/models/webhook_events_response_get_webhook_event.py), [GetWebhookEventErrorBody](agilis_dating/errors/get_webhook_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WebhookEventsResponseGetWebhookEvent](agilis_dating/models/webhook_events_response_get_webhook_event.py)</code> -- S1: Event returned.

**On `Failure`**: `error` is <code>[GetWebhookEventErrorBody](agilis_dating/errors/get_webhook_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_webhook_endpoints(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WebhookEndpointsResponse, ListWebhookEndpointsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Your organisation's webhook endpoints in your key's mode. The signing secret is never returned here: it is shown only when the endpoint is created and when its secret is rolled. Org Admin and Developer API keys only; an Advertiser's key is refused (HTTP 403, `E2`). Endpoints belong to the organisation and to your key's mode: a TEST key sees TEST endpoints only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.list_webhook_endpoints()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEndpointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWebhookEndpointsErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.list_webhook_endpoints()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEndpointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWebhookEndpointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[WebhookEndpointsResponse](agilis_dating/models/webhook_endpoints_response.py), [ListWebhookEndpointsErrorBody](agilis_dating/errors/list_webhook_endpoints_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WebhookEndpointsResponse](agilis_dating/models/webhook_endpoints_response.py)</code> -- S1: Endpoints returned (up to 16).

**On `Failure`**: `error` is <code>[ListWebhookEndpointsErrorBody](agilis_dating/errors/list_webhook_endpoints_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_webhook_events(*, type_: TypeListWebhookEventsOrStr | None = None, delivery_success: bool | None = None, limit: int | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WebhookEventsResponse, ListWebhookEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Webhook events of the last 30 days in your key's mode, newest first, each with its deliveries to your endpoints. Use it to find events your server missed. Org Admin and Developer API keys only; an Advertiser's key is refused (HTTP 403, `E2`). Endpoints belong to the organisation and to your key's mode: a TEST key sees TEST endpoints only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.list_webhook_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWebhookEventsErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.list_webhook_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWebhookEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>type_</code> | <code>[TypeListWebhookEventsOrStr](agilis_dating/models/enums/type_list_webhook_events.py) \| None</code> | Only events of this type.<br>**Default**: <code>None</code> |
| <code>delivery_success</code> | <code>bool \| None</code> | `false`: only events not yet delivered to every endpoint. `true`: only events delivered everywhere.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Page size, 1 to 100. Default 20.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | The `next_cursor` of the previous page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[WebhookEventsResponse](agilis_dating/models/webhook_events_response.py), [ListWebhookEventsErrorBody](agilis_dating/errors/list_webhook_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WebhookEventsResponse](agilis_dating/models/webhook_events_response.py)</code> -- S1: Events returned.

**On `Failure`**: `error` is <code>[ListWebhookEventsErrorBody](agilis_dating/errors/list_webhook_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resend_webhook_event(webhook_event_id: str, *, body: WebhookEventsResendRequest | WebhookEventsResendRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WebhookEventsResendResponse, ResendWebhookEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends an event again now, exactly as first sent (same `id`, so your server can recognise a repeat), to one endpoint or to every endpoint it went to. Events can be resent for 15 days. Endpoints that are turned off are skipped.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.resend_webhook_event(
    "some example string", body=WebhookEventsResendRequest(endpoint_id="we_01JD2X4Q7N8P9R0S1T2V3W4X5Y")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEventsResendResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResendWebhookEventErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.resend_webhook_event(
    "some example string", body=WebhookEventsResendRequest(endpoint_id="we_01JD2X4Q7N8P9R0S1T2V3W4X5Y")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEventsResendResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResendWebhookEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>webhook_event_id</code> | <code>str</code> | The webhook event id. Example: `whevt_01JD2Y8B3C4D5E6F7G8H9J0K1M` |
| <code>body</code> | <code>[WebhookEventsResendRequest](agilis_dating/models/webhook_events_resend_request.py) \| [WebhookEventsResendRequestDict](agilis_dating/models/webhook_events_resend_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[WebhookEventsResendResponse](agilis_dating/models/webhook_events_resend_response.py), [ResendWebhookEventErrorBody](agilis_dating/errors/resend_webhook_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WebhookEventsResendResponse](agilis_dating/models/webhook_events_resend_response.py)</code> -- S1: Sent. `deliveries` has each result.

**On `Failure`**: `error` is <code>[ResendWebhookEventErrorBody](agilis_dating/errors/resend_webhook_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 409, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def roll_webhook_secret(endpoint_id: str, *, body: WebhookEndpointsRollSecretRequest | WebhookEndpointsRollSecretRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WebhookEndpointsRollSecretResponse, RollWebhookSecretErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replaces an endpoint's signing secret. **The new secret is in the response, shown only this once.** Until `expires_in` passes, every event is signed with both the new and the old secret (two `v1` values in `Agilis-Signature`), so you can update your server without missing any.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.roll_webhook_secret(
    "some example string", body=WebhookEndpointsRollSecretRequest(expires_in=ExpiresIn._24H)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEndpointsRollSecretResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RollWebhookSecretErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.roll_webhook_secret(
    "some example string", body=WebhookEndpointsRollSecretRequest(expires_in=ExpiresIn._24H)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEndpointsRollSecretResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RollWebhookSecretErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>endpoint_id</code> | <code>str</code> | The endpoint id. Example: `we_01JD2X4Q7N8P9R0S1T2V3W4X5Y` |
| <code>body</code> | <code>[WebhookEndpointsRollSecretRequest](agilis_dating/models/webhook_endpoints_roll_secret_request.py) \| [WebhookEndpointsRollSecretRequestDict](agilis_dating/models/webhook_endpoints_roll_secret_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[WebhookEndpointsRollSecretResponse](agilis_dating/models/webhook_endpoints_roll_secret_response.py), [RollWebhookSecretErrorBody](agilis_dating/errors/roll_webhook_secret_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WebhookEndpointsRollSecretResponse](agilis_dating/models/webhook_endpoints_roll_secret_response.py)</code> -- S1: Secret replaced.

**On `Failure`**: `error` is <code>[RollWebhookSecretErrorBody](agilis_dating/errors/roll_webhook_secret_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_test_webhook(endpoint_id: str, *, body: WebhookEndpointsTestRequest | WebhookEndpointsTestRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WebhookEndpointsTestResponse, SendTestWebhookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends one sample event to the endpoint now, signed like any other, with `"test": true` in its body, and answers with the result. `data.object` is your organisation's latest Offer or Event in this mode, or `null` if there is none. A test event is never retried and never counts towards the endpoint failing.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.send_test_webhook(
    "some example string", body=WebhookEndpointsTestRequest(type_=Type.OFFER_STARTED)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEndpointsTestResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendTestWebhookErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.send_test_webhook(
    "some example string", body=WebhookEndpointsTestRequest(type_=Type.OFFER_STARTED)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEndpointsTestResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendTestWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>endpoint_id</code> | <code>str</code> | The endpoint id. Example: `we_01JD2X4Q7N8P9R0S1T2V3W4X5Y` |
| <code>body</code> | <code>[WebhookEndpointsTestRequest](agilis_dating/models/webhook_endpoints_test_request.py) \| [WebhookEndpointsTestRequestDict](agilis_dating/models/webhook_endpoints_test_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[WebhookEndpointsTestResponse](agilis_dating/models/webhook_endpoints_test_response.py), [SendTestWebhookErrorBody](agilis_dating/errors/send_test_webhook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WebhookEndpointsTestResponse](agilis_dating/models/webhook_endpoints_test_response.py)</code> -- S1: Sent. `delivery.status` is `succeeded` when your server answered 2xx within 10 seconds, otherwise `failed` with `last_http_status` or `last_error`.

**On `Failure`**: `error` is <code>[SendTestWebhookErrorBody](agilis_dating/errors/send_test_webhook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_webhook_endpoint(endpoint_id: str, *, body: WebhookEndpointsRequestUpdateWebhookEndpoint | WebhookEndpointsRequestUpdateWebhookEndpointDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WebhookEndpointsResponseWithId, UpdateWebhookEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes an endpoint. Send only what changes. Turning an endpoint back on (`enabled`) clears its failing state; events that stopped being retried while it was off are not sent again unless you resend them. An endpoint that Agilis support turned off can only be turned back on by Agilis support.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.update_webhook_endpoint(
    "some example string", body=WebhookEndpointsRequestUpdateWebhookEndpoint(enabled_events=[EnabledEvent.U002A])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEndpointsResponseWithId
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWebhookEndpointErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.update_webhook_endpoint(
    "some example string", body=WebhookEndpointsRequestUpdateWebhookEndpoint(enabled_events=[EnabledEvent.U002A])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WebhookEndpointsResponseWithId
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWebhookEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>endpoint_id</code> | <code>str</code> | The endpoint id. Example: `we_01JD2X4Q7N8P9R0S1T2V3W4X5Y` |
| <code>body</code> | <code>[WebhookEndpointsRequestUpdateWebhookEndpoint](agilis_dating/models/webhook_endpoints_request_update_webhook_endpoint.py) \| [WebhookEndpointsRequestUpdateWebhookEndpointDict](agilis_dating/models/webhook_endpoints_request_update_webhook_endpoint.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](agilis_dating/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](agilis_dating/core/results.py)&#91;[WebhookEndpointsResponseWithId](agilis_dating/models/webhook_endpoints_response_with_id.py), [UpdateWebhookEndpointErrorBody](agilis_dating/errors/update_webhook_endpoint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WebhookEndpointsResponseWithId](agilis_dating/models/webhook_endpoints_response_with_id.py)</code> -- S1: Endpoint updated.

**On `Failure`**: `error` is <code>[UpdateWebhookEndpointErrorBody](agilis_dating/errors/update_webhook_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429 | <code>[ReturnCode](agilis_dating/models/return_code.py)</code> |
| anything unmapped | <code>[RawError](agilis_dating/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

