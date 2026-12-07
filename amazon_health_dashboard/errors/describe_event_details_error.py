from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEventDetailsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEventDetailsError:
    def map(self, status_code: int, content: bytes) -> DescribeEventDetailsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_event_details_error_mapper: Final[ErrorMapper[DescribeEventDetailsErrorBody]] = _DescribeEventDetailsError()
