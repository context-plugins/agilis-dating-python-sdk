from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

ResumeOfferErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _ResumeOfferError:
    def map(self, status_code: int, content: bytes) -> ResumeOfferErrorBody:
        match status_code:
            case 401 | 429:
                return decode_json[ReturnCode](content)
            case _:
                return RawError(status_code, content)


resume_offer_error_mapper: Final[ErrorMapper[ResumeOfferErrorBody]] = _ResumeOfferError()
