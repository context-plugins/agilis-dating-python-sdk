from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .object import Object, ObjectDict


class DataInvoiceCreatedRequest(SdkBaseModel):
    object_: Object = Field(alias="object")
    """The invoice. Download it from the Ad Portal's Invoices page."""


class DataInvoiceCreatedRequestDict(TypedDict):
    object_: ObjectDict
