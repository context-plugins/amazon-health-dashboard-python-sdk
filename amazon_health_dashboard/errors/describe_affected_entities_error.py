from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAffectedEntitiesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAffectedEntitiesError:
    def map(self, status_code: int, content: bytes) -> DescribeAffectedEntitiesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_affected_entities_error_mapper: Final[
    ErrorMapper[DescribeAffectedEntitiesErrorBody]
] = _DescribeAffectedEntitiesError()
