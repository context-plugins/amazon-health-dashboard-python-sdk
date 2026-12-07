from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAffectedEntitiesForOrganizationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAffectedEntitiesForOrganizationError:
    def map(self, status_code: int, content: bytes) -> DescribeAffectedEntitiesForOrganizationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_affected_entities_for_organization_error_mapper: Final[
    ErrorMapper[DescribeAffectedEntitiesForOrganizationErrorBody]
] = _DescribeAffectedEntitiesForOrganizationError()
