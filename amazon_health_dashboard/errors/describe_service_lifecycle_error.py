from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeServiceLifecycleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeServiceLifecycleError:
    def map(self, status_code: int, content: bytes) -> DescribeServiceLifecycleErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_service_lifecycle_error_mapper: Final[
    ErrorMapper[DescribeServiceLifecycleErrorBody]
] = _DescribeServiceLifecycleError()
