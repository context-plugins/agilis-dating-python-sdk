from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebhookEndpointsResponseDeleteWebhookEndpoint(SdkBaseModel):
    return_code: Optional[str] = UNSET
    id: Optional[str] = UNSET
    deleted: Optional[bool] = UNSET


class WebhookEndpointsResponseDeleteWebhookEndpointDict(TypedDict):
    return_code: NotRequired[str]
    id: NotRequired[str]
    deleted: NotRequired[bool]
