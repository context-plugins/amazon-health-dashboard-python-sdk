from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisableHealthServiceAccessForOrganizationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisableHealthServiceAccessForOrganizationError:
    def map(self, status_code: int, content: bytes) -> DisableHealthServiceAccessForOrganizationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disable_health_service_access_for_organization_error_mapper: Final[
    ErrorMapper[DisableHealthServiceAccessForOrganizationErrorBody]
] = _DisableHealthServiceAccessForOrganizationError()
