from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEventDetailsForOrganizationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEventDetailsForOrganizationError:
    def map(self, status_code: int, content: bytes) -> DescribeEventDetailsForOrganizationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_event_details_for_organization_error_mapper: Final[
    ErrorMapper[DescribeEventDetailsForOrganizationErrorBody]
] = _DescribeEventDetailsForOrganizationError()
