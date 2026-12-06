from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

EstimateOfferPriceErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _EstimateOfferPriceError:
    def map(self, status_code: int, content: bytes) -> EstimateOfferPriceErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429:
                return decode_json[ReturnCode](content)
            case _:
                return RawError(status_code, content)


estimate_offer_price_error_mapper: Final[ErrorMapper[EstimateOfferPriceErrorBody]] = _EstimateOfferPriceError()
