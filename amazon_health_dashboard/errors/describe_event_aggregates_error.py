from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEventAggregatesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEventAggregatesError:
    def map(self, status_code: int, content: bytes) -> DescribeEventAggregatesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_event_aggregates_error_mapper: Final[
    ErrorMapper[DescribeEventAggregatesErrorBody]
] = _DescribeEventAggregatesError()
