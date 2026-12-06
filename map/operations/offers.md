<!-- Generated file — do not edit; regenerated with the SDK. -->

# Offers — operations

Accessor: `client.offers` · Source: `agilis_dating/apis/offers.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.offers.add_test_funds

- **Route**: `POST /balance/test-funds`
- **Auth**: `api_key`
- **Signature**: `def add_test_funds(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `BalanceTestFundsResponse`
- **Returns (raw)**: `ApiResult[BalanceTestFundsResponse, AddTestFundsErrorBody]`
- **Error**: `AddTestFundsErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 403, 429] · `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `BalanceTestFundsResponse` | `agilis_dating/models/balance_test_funds_response.py` |
| `AddTestFundsErrorBody` | `agilis_dating/errors/add_test_funds_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.offers.create_offer

- **Route**: `POST /offers`
- **Auth**: `api_key`
- **Signature**: `def create_offer(idempotency_key: str, category_id: int, title: str, description: str, push_notification_title: str, push_notification_message: str, url: str, image: FileInput, location: list[float], radius: int, start_datetime: RFC3339DateTime, expiry_datetime: RFC3339DateTime, payment_method: PaymentMethodAgilisAdvertisingRestApiOffersOrStr, environment: EnvironmentCreateOfferOrStr, *, dry_run: bool | None = None, terms_and_conditions: str | None = None, advertised_name: str | None = None, button_preset: ButtonPresetOrStr | None = None, button_text: str | None = None, gender: list[GenderAllOrStr] | None = None, interests: list[int] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `idempotency_key`, `category_id`, `title`, `description`, `push_notification_title`, `push_notification_message`, `url`, `image`, `location`, `radius`, `start_datetime`, `expiry_datetime`, `payment_method`, `environment`
- **Params**: `dry_run` — query · `idempotency_key` — header `Idempotency-Key` · `category_id` — multipart field · `title` — multipart field · `description` — multipart field · `push_notification_title` — multipart field · `push_notification_message` — multipart field · `url` — multipart field · `image` — multipart file · `location` — multipart field · `radius` — multipart field · `start_datetime` — multipart field · `expiry_datetime` — multipart field · `payment_method` — multipart field · `environment` — multipart field · `terms_and_conditions` — multipart field · `advertised_name` — multipart field · `button_preset` — multipart field · `button_text` — multipart field · `gender` — multipart field · `interests` — multipart field
- **Returns (parsed)**: `OffersResponse`
- **Returns (raw)**: `ApiResult[OffersResponse, CreateOfferErrorBody]`
- **Error**: `CreateOfferErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [400, 401, 403, 409, 422, 429] · `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentMethodAgilisAdvertisingRestApiOffersOrStr` | `agilis_dating/models/enums/payment_method_agilis_advertising_rest_api_offers.py` |
| `EnvironmentCreateOfferOrStr` | `agilis_dating/models/enums/environment_create_offer.py` |
| `ButtonPresetOrStr` | `agilis_dating/models/enums/button_preset.py` |
| `GenderAllOrStr` | `agilis_dating/models/enums/gender_all.py` |
| `OffersResponse` | `agilis_dating/models/offers_response.py` |
| `CreateOfferErrorBody` | `agilis_dating/errors/create_offer_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.offers.delete_offer

- **Route**: `DELETE /offers/{offer_id}`
- **Auth**: `api_key`
- **Signature**: `def delete_offer(offer_id: int, *, dry_run: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `offer_id`
- **Params**: `offer_id` — path · `dry_run` — query
- **Returns (parsed)**: `OffersResponseDeleteOffer`
- **Returns (raw)**: `ApiResult[OffersResponseDeleteOffer, DeleteOfferErrorBody]`
- **Error**: `DeleteOfferErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 409, 429] · `RawError` [503, anything unmapped]

| Type | Source |
| --- | --- |
| `OffersResponseDeleteOffer` | `agilis_dating/models/offers_response_delete_offer.py` |
| `DeleteOfferErrorBody` | `agilis_dating/errors/delete_offer_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.offers.estimate_offer_price

- **Route**: `POST /offers/price-estimate`
- **Auth**: `api_key`
- **Signature**: `def estimate_offer_price(body: OffersPriceEstimateRequest | OffersPriceEstimateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `OffersPriceEstimateResponse`
- **Returns (raw)**: `ApiResult[OffersPriceEstimateResponse, EstimateOfferPriceErrorBody]`
- **Error**: `EstimateOfferPriceErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OffersPriceEstimateRequest` | `agilis_dating/models/offers_price_estimate_request.py` |
| `OffersPriceEstimateRequestDict` | `agilis_dating/models/offers_price_estimate_request.py` |
| `OffersPriceEstimateResponse` | `agilis_dating/models/offers_price_estimate_response.py` |
| `EstimateOfferPriceErrorBody` | `agilis_dating/errors/estimate_offer_price_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.offers.get_offer

- **Route**: `GET /offers/{offer_id}`
- **Auth**: `api_key`
- **Signature**: `def get_offer(offer_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `offer_id`
- **Params**: `offer_id` — path
- **Returns (parsed)**: `Offer`
- **Returns (raw)**: `ApiResult[Offer, GetOfferErrorBody]`
- **Error**: `GetOfferErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 404, 429] · `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `Offer` | `agilis_dating/models/offer.py` |
| `GetOfferErrorBody` | `agilis_dating/errors/get_offer_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.offers.get_offer_analytics

- **Route**: `GET /offers/{offer_id}/analytics`
- **Auth**: `api_key`
- **Signature**: `def get_offer_analytics(offer_id: int, interval: IntervalOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `offer_id`, `interval`
- **Params**: `offer_id` — path · `interval` — query
- **Returns (parsed)**: `OfferAnalytics`
- **Returns (raw)**: `ApiResult[OfferAnalytics, GetOfferAnalyticsErrorBody]`
- **Error**: `GetOfferAnalyticsErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [400, 401, 429] · `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `IntervalOrStr` | `agilis_dating/models/enums/interval.py` |
| `OfferAnalytics` | `agilis_dating/models/offer_analytics.py` |
| `GetOfferAnalyticsErrorBody` | `agilis_dating/errors/get_offer_analytics_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.offers.list_categories

- **Route**: `GET /categories`
- **Auth**: `api_key`
- **Signature**: `def list_categories(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `CategoriesResponse`
- **Returns (raw)**: `ApiResult[CategoriesResponse, ListCategoriesErrorBody]`
- **Error**: `ListCategoriesErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 429] · `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `CategoriesResponse` | `agilis_dating/models/categories_response.py` |
| `ListCategoriesErrorBody` | `agilis_dating/errors/list_categories_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.offers.list_interests

- **Route**: `GET /interests`
- **Auth**: `api_key`
- **Signature**: `def list_interests(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `InterestsResponse`
- **Returns (raw)**: `ApiResult[InterestsResponse, ListInterestsErrorBody]`
- **Error**: `ListInterestsErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 429] · `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `InterestsResponse` | `agilis_dating/models/interests_response.py` |
| `ListInterestsErrorBody` | `agilis_dating/errors/list_interests_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.offers.list_offers

- **Route**: `GET /offers`
- **Auth**: `api_key`
- **Signature**: `def list_offers(environment: EnvironmentListOffersOrStr, *, limit: int | None = None, cursor: str | None = None, offer_status: OfferStatusOrStr | None = None, created_after: RFC3339DateTime | None = None, created_before: RFC3339DateTime | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `environment`
- **Params**: `environment` — query · `limit` — query · `cursor` — query · `offer_status` — query · `created_after` — query · `created_before` — query
- **Returns (parsed)**: `OffersResponseListOffers`
- **Returns (raw)**: `ApiResult[OffersResponseListOffers, ListOffersErrorBody]`
- **Error**: `ListOffersErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [400, 401, 403, 429] · `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `EnvironmentListOffersOrStr` | `agilis_dating/models/enums/environment_list_offers.py` |
| `OfferStatusOrStr` | `agilis_dating/models/enums/offer_status.py` |
| `OffersResponseListOffers` | `agilis_dating/models/offers_response_list_offers.py` |
| `ListOffersErrorBody` | `agilis_dating/errors/list_offers_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.offers.pause_offer

- **Route**: `POST /offers/{offer_id}/pause`
- **Auth**: `api_key`
- **Signature**: `def pause_offer(offer_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `offer_id`
- **Params**: `offer_id` — path
- **Returns (parsed)**: `OffersPauseResponse`
- **Returns (raw)**: `ApiResult[OffersPauseResponse, PauseOfferErrorBody]`
- **Error**: `PauseOfferErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OffersPauseResponse` | `agilis_dating/models/offers_pause_response.py` |
| `PauseOfferErrorBody` | `agilis_dating/errors/pause_offer_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

### client.offers.resume_offer

- **Route**: `POST /offers/{offer_id}/resume`
- **Auth**: `api_key`
- **Signature**: `def resume_offer(offer_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `offer_id`
- **Params**: `offer_id` — path
- **Returns (parsed)**: `OffersResumeResponse`
- **Returns (raw)**: `ApiResult[OffersResumeResponse, ResumeOfferErrorBody]`
- **Error**: `ResumeOfferErrorBody` — **Case A (typed)**
- **Error arms**: `ReturnCode` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OffersResumeResponse` | `agilis_dating/models/offers_resume_response.py` |
| `ResumeOfferErrorBody` | `agilis_dating/errors/resume_offer_error.py` |
| `ReturnCode` | `agilis_dating/models/return_code.py` |

