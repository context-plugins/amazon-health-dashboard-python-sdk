from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEventTypesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEventTypesError:
    def map(self, status_code: int, content: bytes) -> DescribeEventTypesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_event_types_error_mapper: Final[ErrorMapper[DescribeEventTypesErrorBody]] = _DescribeEventTypesError()
