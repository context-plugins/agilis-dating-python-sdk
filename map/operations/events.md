<!-- Generated file — do not edit; regenerated with the SDK. -->

# Events — operations

Accessor: `client.events` · Source: `agilis_dating/apis/events.py` · 12 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.events.cancel_event

- **Route**: `POST /events/{event_id}/cancel`
- **Auth**: `api_key`
- **Signature**: `def cancel_event(event_id: int, *, dry_run: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `event_id` — path · `dry_run` — query
- **Returns (parsed)**: `EventsCancelResponse`
- **Returns (raw)**: `ApiResult[EventsCancelResponse, CancelEventErrorBody]`
- **Error**: `CancelEventErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventsCancelResponse` | `agilis_dating/models/events_cancel_response.py` |
| `CancelEventErrorBody` | `agilis_dating/errors/cancel_event_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.events.delete_event

- **Route**: `DELETE /events/{event_id}`
- **Auth**: `api_key`
- **Signature**: `def delete_event(event_id: int, *, dry_run: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `event_id` — path · `dry_run` — query
- **Returns (parsed)**: `EventsResponseDeleteEvent`
- **Returns (raw)**: `ApiResult[EventsResponseDeleteEvent, DeleteEventErrorBody]`
- **Error**: `DeleteEventErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventsResponseDeleteEvent` | `agilis_dating/models/events_response_delete_event.py` |
| `DeleteEventErrorBody` | `agilis_dating/errors/delete_event_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.events.edit_event

- **Route**: `PATCH /events/{event_id}`
- **Auth**: `api_key`
- **Signature**: `def edit_event(event_id: int, *, title: str | None = None, description: str | None = None, url: str | None = None, advertised_name: str | None = None, venue_name: str | None = None, address: str | None = None, city: str | None = None, country_code: str | None = None, location: str | None = None, price_min: str | None = None, price_max: str | None = None, currency: str | None = None, image: FileInput | None = None, preview_token: str | None = None, source_event_id: str | None = None, crop_x: int | None = None, crop_y: int | None = None, crop_w: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `event_id` — path · `title` — multipart field · `description` — multipart field · `url` — multipart field · `advertised_name` — multipart field · `venue_name` — multipart field · `address` — multipart field · `city` — multipart field · `country_code` — multipart field · `location` — multipart field · `price_min` — multipart field · `price_max` — multipart field · `currency` — multipart field · `image` — multipart file · `preview_token` — multipart field · `source_event_id` — multipart field · `crop_x` — multipart field `crop[x]` · `crop_y` — multipart field `crop[y]` · `crop_w` — multipart field `crop[w]`
- **Returns (parsed)**: `EventsResponseEditEvent`
- **Returns (raw)**: `ApiResult[EventsResponseEditEvent, EditEventErrorBody]`
- **Error**: `EditEventErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventsResponseEditEvent` | `agilis_dating/models/events_response_edit_event.py` |
| `EditEventErrorBody` | `agilis_dating/errors/edit_event_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.events.get_event

- **Route**: `GET /events/{event_id}`
- **Auth**: `api_key`
- **Signature**: `def get_event(event_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `event_id` — path
- **Returns (parsed)**: `Event`
- **Returns (raw)**: `ApiResult[Event, GetEventErrorBody]`
- **Error**: `GetEventErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Event` | `agilis_dating/models/event.py` |
| `GetEventErrorBody` | `agilis_dating/errors/get_event_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.events.get_event_analytics

- **Route**: `GET /events/{event_id}/analytics`
- **Auth**: `api_key`
- **Signature**: `def get_event_analytics(event_id: int, interval: IntervalOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `interval`
- **Params**: `event_id` — path · `interval` — query
- **Returns (parsed)**: `EventsAnalyticsResponse`
- **Returns (raw)**: `ApiResult[EventsAnalyticsResponse, GetEventAnalyticsErrorBody]`
- **Error**: `GetEventAnalyticsErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [400, 401, 404, 429] · `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `IntervalOrStr` | `agilis_dating/models/enums/interval.py` |
| `EventsAnalyticsResponse` | `agilis_dating/models/events_analytics_response.py` |
| `GetEventAnalyticsErrorBody` | `agilis_dating/errors/get_event_analytics_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.events.get_event_config

- **Route**: `GET /event-config`
- **Auth**: `api_key`
- **Signature**: `def get_event_config(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `EventConfigResponse`
- **Returns (raw)**: `ApiResult[EventConfigResponse, GetEventConfigErrorBody]`
- **Error**: `GetEventConfigErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventConfigResponse` | `agilis_dating/models/event_config_response.py` |
| `GetEventConfigErrorBody` | `agilis_dating/errors/get_event_config_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.events.list_event_categories

- **Route**: `GET /event-categories`
- **Auth**: `api_key`
- **Signature**: `def list_event_categories(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `EventCategoriesResponse`
- **Returns (raw)**: `ApiResult[EventCategoriesResponse, ListEventCategoriesErrorBody]`
- **Error**: `ListEventCategoriesErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 429] · `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `EventCategoriesResponse` | `agilis_dating/models/event_categories_response.py` |
| `ListEventCategoriesErrorBody` | `agilis_dating/errors/list_event_categories_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.events.list_event_currencies

- **Route**: `GET /event-currencies`
- **Auth**: `api_key`
- **Signature**: `def list_event_currencies(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `EventCurrenciesResponse`
- **Returns (raw)**: `ApiResult[EventCurrenciesResponse, ListEventCurrenciesErrorBody]`
- **Error**: `ListEventCurrenciesErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventCurrenciesResponse` | `agilis_dating/models/event_currencies_response.py` |
| `ListEventCurrenciesErrorBody` | `agilis_dating/errors/list_event_currencies_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.events.list_events

- **Route**: `GET /events`
- **Auth**: `api_key`
- **Signature**: `def list_events(environment: EnvironmentListEventsOrStr, *, limit: int | None = None, cursor: str | None = None, event_status: EventStatusOrStr | None = None, owner_user_id: int | None = None, created_after: RFC3339DateTime | None = None, created_before: RFC3339DateTime | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `environment`
- **Params**: `environment` — query · `limit` — query · `cursor` — query · `event_status` — query · `owner_user_id` — query · `created_after` — query · `created_before` — query
- **Returns (parsed)**: `EventsResponseListEvents`
- **Returns (raw)**: `ApiResult[EventsResponseListEvents, ListEventsErrorBody]`
- **Error**: `ListEventsErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [400, 401, 403, 429] · `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `EnvironmentListEventsOrStr` | `agilis_dating/models/enums/environment_list_events.py` |
| `EventStatusOrStr` | `agilis_dating/models/enums/event_status.py` |
| `EventsResponseListEvents` | `agilis_dating/models/events_response_list_events.py` |
| `ListEventsErrorBody` | `agilis_dating/errors/list_events_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.events.preview_event

- **Route**: `POST /events/preview`
- **Auth**: `api_key`
- **Signature**: `def preview_event(title: str, description: str, venue_name: str, address: str, city: str, country_code: str, location: list[float], starts_at: RFC3339DateTime, ends_at: RFC3339DateTime, url: str, environment: EnvironmentModelOrStr, *, advertised_name: str | None = None, price_min: float | None = None, price_max: float | None = None, currency: str | None = None, image: FileInput | None = None, crop_x: int | None = None, crop_y: int | None = None, crop_w: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `title`, `description`, `venue_name`, `address`, `city`, `country_code`, `location`, `starts_at`, `ends_at`, `url`, `environment`
- **Params**: `title` — multipart field · `description` — multipart field · `venue_name` — multipart field · `address` — multipart field · `city` — multipart field · `country_code` — multipart field · `location` — multipart field · `starts_at` — multipart field · `ends_at` — multipart field · `url` — multipart field · `environment` — multipart field · `advertised_name` — multipart field · `price_min` — multipart field · `price_max` — multipart field · `currency` — multipart field · `image` — multipart file · `crop_x` — multipart field `crop[x]` · `crop_y` — multipart field `crop[y]` · `crop_w` — multipart field `crop[w]`
- **Returns (parsed)**: `EventsPreviewResponse`
- **Returns (raw)**: `ApiResult[EventsPreviewResponse, PreviewEventErrorBody]`
- **Error**: `PreviewEventErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EnvironmentModelOrStr` | `agilis_dating/models/enums/environment_model.py` |
| `EventsPreviewResponse` | `agilis_dating/models/events_preview_response.py` |
| `PreviewEventErrorBody` | `agilis_dating/errors/preview_event_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.events.publish_event

- **Route**: `POST /events`
- **Auth**: `api_key`
- **Signature**: `def publish_event(idempotency_key: str, title: str, description: str, venue_name: str, address: str, city: str, country_code: str, location: list[float], starts_at: RFC3339DateTime, ends_at: RFC3339DateTime, url: str, payment_method: PaymentMethodOrStr, environment: EnvironmentPublishEventOrStr, *, dry_run: bool | None = None, advertised_name: str | None = None, price_min: float | None = None, price_max: float | None = None, currency: str | None = None, image: FileInput | None = None, preview_token: str | None = None, source_event_id: int | None = None, crop_x: int | None = None, crop_y: int | None = None, crop_w: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `title`, `description`, `venue_name`, `address`, `city`, `country_code`, `location`, `starts_at`, `ends_at`, `url`, `payment_method`, `environment`
- **Params**: `dry_run` — query · `idempotency_key` — header `Idempotency-Key` · `title` — multipart field · `description` — multipart field · `venue_name` — multipart field · `address` — multipart field · `city` — multipart field · `country_code` — multipart field · `location` — multipart field · `starts_at` — multipart field · `ends_at` — multipart field · `url` — multipart field · `payment_method` — multipart field · `environment` — multipart field · `advertised_name` — multipart field · `price_min` — multipart field · `price_max` — multipart field · `currency` — multipart field · `image` — multipart file · `preview_token` — multipart field · `source_event_id` — multipart field · `crop_x` — multipart field `crop[x]` · `crop_y` — multipart field `crop[y]` · `crop_w` — multipart field `crop[w]`
- **Returns (parsed)**: `EventsResponse`
- **Returns (raw)**: `ApiResult[EventsResponse, PublishEventErrorBody]`
- **Error**: `PublishEventErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [400, 401, 403, 409, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentMethodOrStr` | `agilis_dating/models/enums/payment_method.py` |
| `EnvironmentPublishEventOrStr` | `agilis_dating/models/enums/environment_publish_event.py` |
| `EventsResponse` | `agilis_dating/models/events_response.py` |
| `PublishEventErrorBody` | `agilis_dating/errors/publish_event_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.events.reschedule_event

- **Route**: `POST /events/{event_id}/reschedule`
- **Auth**: `api_key`
- **Signature**: `def reschedule_event(event_id: int, body: EventsRescheduleRequest | EventsRescheduleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `body`
- **Params**: `event_id` — path · `body` — JSON body
- **Returns (parsed)**: `EventsRescheduleResponse`
- **Returns (raw)**: `ApiResult[EventsRescheduleResponse, RescheduleEventErrorBody]`
- **Error**: `RescheduleEventErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventsRescheduleRequest` | `agilis_dating/models/events_reschedule_request.py` |
| `EventsRescheduleRequestDict` | `agilis_dating/models/events_reschedule_request.py` |
| `EventsRescheduleResponse` | `agilis_dating/models/events_reschedule_response.py` |
| `RescheduleEventErrorBody` | `agilis_dating/errors/reschedule_event_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

