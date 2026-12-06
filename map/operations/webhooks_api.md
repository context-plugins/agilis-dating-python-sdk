<!-- Generated file — do not edit; regenerated with the SDK. -->

# WebhooksApi — operations

Accessor: `client.webhooks_api` · Source: `agilis_dating/apis/webhooks_api.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.webhooks_api.create_webhook_endpoint

- **Route**: `POST /webhook-endpoints`
- **Auth**: `api_key`
- **Signature**: `def create_webhook_endpoint(body: WebhookEndpointsRequest | WebhookEndpointsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `WebhookEndpointsResponseCreateWebhookEndpoint`
- **Returns (raw)**: `ApiResult[WebhookEndpointsResponseCreateWebhookEndpoint, CreateWebhookEndpointErrorBody]`
- **Error**: `CreateWebhookEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [400, 401, 403, 409, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookEndpointsRequest` | `agilis_dating/models/webhook_endpoints_request.py` |
| `WebhookEndpointsRequestDict` | `agilis_dating/models/webhook_endpoints_request.py` |
| `WebhookEndpointsResponseCreateWebhookEndpoint` | `agilis_dating/models/webhook_endpoints_response_create_webhook_endpoint.py` |
| `CreateWebhookEndpointErrorBody` | `agilis_dating/errors/create_webhook_endpoint_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.webhooks_api.delete_webhook_endpoint

- **Route**: `DELETE /webhook-endpoints/{endpoint_id}`
- **Auth**: `api_key`
- **Signature**: `def delete_webhook_endpoint(endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `endpoint_id`
- **Params**: `endpoint_id` — path
- **Returns (parsed)**: `WebhookEndpointsResponseDeleteWebhookEndpoint`
- **Returns (raw)**: `ApiResult[WebhookEndpointsResponseDeleteWebhookEndpoint, DeleteWebhookEndpointErrorBody]`
- **Error**: `DeleteWebhookEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 403, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookEndpointsResponseDeleteWebhookEndpoint` | `agilis_dating/models/webhook_endpoints_response_delete_webhook_endpoint.py` |
| `DeleteWebhookEndpointErrorBody` | `agilis_dating/errors/delete_webhook_endpoint_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.webhooks_api.get_webhook_endpoint

- **Route**: `GET /webhook-endpoints/{endpoint_id}`
- **Auth**: `api_key`
- **Signature**: `def get_webhook_endpoint(endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `endpoint_id`
- **Params**: `endpoint_id` — path
- **Returns (parsed)**: `WebhookEndpointsResponseWithId`
- **Returns (raw)**: `ApiResult[WebhookEndpointsResponseWithId, GetWebhookEndpointErrorBody]`
- **Error**: `GetWebhookEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 403, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookEndpointsResponseWithId` | `agilis_dating/models/webhook_endpoints_response_with_id.py` |
| `GetWebhookEndpointErrorBody` | `agilis_dating/errors/get_webhook_endpoint_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.webhooks_api.get_webhook_event

- **Route**: `GET /webhook-events/{webhook_event_id}`
- **Auth**: `api_key`
- **Signature**: `def get_webhook_event(webhook_event_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `webhook_event_id`
- **Params**: `webhook_event_id` — path
- **Returns (parsed)**: `WebhookEventsResponseGetWebhookEvent`
- **Returns (raw)**: `ApiResult[WebhookEventsResponseGetWebhookEvent, GetWebhookEventErrorBody]`
- **Error**: `GetWebhookEventErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 403, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookEventsResponseGetWebhookEvent` | `agilis_dating/models/webhook_events_response_get_webhook_event.py` |
| `GetWebhookEventErrorBody` | `agilis_dating/errors/get_webhook_event_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.webhooks_api.list_webhook_endpoints

- **Route**: `GET /webhook-endpoints`
- **Auth**: `api_key`
- **Signature**: `def list_webhook_endpoints(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `WebhookEndpointsResponse`
- **Returns (raw)**: `ApiResult[WebhookEndpointsResponse, ListWebhookEndpointsErrorBody]`
- **Error**: `ListWebhookEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookEndpointsResponse` | `agilis_dating/models/webhook_endpoints_response.py` |
| `ListWebhookEndpointsErrorBody` | `agilis_dating/errors/list_webhook_endpoints_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.webhooks_api.list_webhook_events

- **Route**: `GET /webhook-events`
- **Auth**: `api_key`
- **Signature**: `def list_webhook_events(*, type_: TypeListWebhookEventsOrStr | None = None, delivery_success: bool | None = None, limit: int | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `type_` — query `type` · `delivery_success` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `WebhookEventsResponse`
- **Returns (raw)**: `ApiResult[WebhookEventsResponse, ListWebhookEventsErrorBody]`
- **Error**: `ListWebhookEventsErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeListWebhookEventsOrStr` | `agilis_dating/models/enums/type_list_webhook_events.py` |
| `WebhookEventsResponse` | `agilis_dating/models/webhook_events_response.py` |
| `ListWebhookEventsErrorBody` | `agilis_dating/errors/list_webhook_events_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.webhooks_api.resend_webhook_event

- **Route**: `POST /webhook-events/{webhook_event_id}/resend`
- **Auth**: `api_key`
- **Signature**: `def resend_webhook_event(webhook_event_id: str, *, body: WebhookEventsResendRequest | WebhookEventsResendRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `webhook_event_id`
- **Params**: `webhook_event_id` — path · `body` — JSON body
- **Returns (parsed)**: `WebhookEventsResendResponse`
- **Returns (raw)**: `ApiResult[WebhookEventsResendResponse, ResendWebhookEventErrorBody]`
- **Error**: `ResendWebhookEventErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 403, 404, 409, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookEventsResendRequest` | `agilis_dating/models/webhook_events_resend_request.py` |
| `WebhookEventsResendRequestDict` | `agilis_dating/models/webhook_events_resend_request.py` |
| `WebhookEventsResendResponse` | `agilis_dating/models/webhook_events_resend_response.py` |
| `ResendWebhookEventErrorBody` | `agilis_dating/errors/resend_webhook_event_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.webhooks_api.roll_webhook_secret

- **Route**: `POST /webhook-endpoints/{endpoint_id}/roll-secret`
- **Auth**: `api_key`
- **Signature**: `def roll_webhook_secret(endpoint_id: str, *, body: WebhookEndpointsRollSecretRequest | WebhookEndpointsRollSecretRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `endpoint_id`
- **Params**: `endpoint_id` — path · `body` — JSON body
- **Returns (parsed)**: `WebhookEndpointsRollSecretResponse`
- **Returns (raw)**: `ApiResult[WebhookEndpointsRollSecretResponse, RollWebhookSecretErrorBody]`
- **Error**: `RollWebhookSecretErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [400, 401, 403, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookEndpointsRollSecretRequest` | `agilis_dating/models/webhook_endpoints_roll_secret_request.py` |
| `WebhookEndpointsRollSecretRequestDict` | `agilis_dating/models/webhook_endpoints_roll_secret_request.py` |
| `WebhookEndpointsRollSecretResponse` | `agilis_dating/models/webhook_endpoints_roll_secret_response.py` |
| `RollWebhookSecretErrorBody` | `agilis_dating/errors/roll_webhook_secret_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.webhooks_api.send_test_webhook

- **Route**: `POST /webhook-endpoints/{endpoint_id}/test`
- **Auth**: `api_key`
- **Signature**: `def send_test_webhook(endpoint_id: str, *, body: WebhookEndpointsTestRequest | WebhookEndpointsTestRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `endpoint_id`
- **Params**: `endpoint_id` — path · `body` — JSON body
- **Returns (parsed)**: `WebhookEndpointsTestResponse`
- **Returns (raw)**: `ApiResult[WebhookEndpointsTestResponse, SendTestWebhookErrorBody]`
- **Error**: `SendTestWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [400, 401, 403, 404, 409, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookEndpointsTestRequest` | `agilis_dating/models/webhook_endpoints_test_request.py` |
| `WebhookEndpointsTestRequestDict` | `agilis_dating/models/webhook_endpoints_test_request.py` |
| `WebhookEndpointsTestResponse` | `agilis_dating/models/webhook_endpoints_test_response.py` |
| `SendTestWebhookErrorBody` | `agilis_dating/errors/send_test_webhook_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.webhooks_api.update_webhook_endpoint

- **Route**: `PATCH /webhook-endpoints/{endpoint_id}`
- **Auth**: `api_key`
- **Signature**: `def update_webhook_endpoint(endpoint_id: str, *, body: WebhookEndpointsRequestUpdateWebhookEndpoint | WebhookEndpointsRequestUpdateWebhookEndpointDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `endpoint_id`
- **Params**: `endpoint_id` — path · `body` — JSON body
- **Returns (parsed)**: `WebhookEndpointsResponseWithId`
- **Returns (raw)**: `ApiResult[WebhookEndpointsResponseWithId, UpdateWebhookEndpointErrorBody]`
- **Error**: `UpdateWebhookEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [400, 401, 403, 404, 409, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookEndpointsRequestUpdateWebhookEndpoint` | `agilis_dating/models/webhook_endpoints_request_update_webhook_endpoint.py` |
| `WebhookEndpointsRequestUpdateWebhookEndpointDict` | `agilis_dating/models/webhook_endpoints_request_update_webhook_endpoint.py` |
| `WebhookEndpointsResponseWithId` | `agilis_dating/models/webhook_endpoints_response_with_id.py` |
| `UpdateWebhookEndpointErrorBody` | `agilis_dating/errors/update_webhook_endpoint_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

