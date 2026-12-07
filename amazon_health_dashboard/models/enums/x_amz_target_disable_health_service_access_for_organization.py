from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisableHealthServiceAccessForOrganization(str, Enum):
    AWS_HEALTH_20160804_DISABLE_HEALTH_SERVICE_ACCESS_FOR_ORGANIZATION = "AWSHealth_20160804.DisableHealthServiceAccessForOrganization"

    __str__ = str.__str__


XAmzTargetDisableHealthServiceAccessForOrganizationOrStr: TypeAlias = Annotated[
    XAmzTargetDisableHealthServiceAccessForOrganization | str,
    open_enum_validator(XAmzTargetDisableHealthServiceAccessForOrganization),
]
