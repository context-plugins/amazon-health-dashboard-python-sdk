from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEnableHealthServiceAccessForOrganization(str, Enum):
    AWS_HEALTH_20160804_ENABLE_HEALTH_SERVICE_ACCESS_FOR_ORGANIZATION = "AWSHealth_20160804.EnableHealthServiceAccessForOrganization"

    __str__ = str.__str__


XAmzTargetEnableHealthServiceAccessForOrganizationOrStr: TypeAlias = Annotated[
    XAmzTargetEnableHealthServiceAccessForOrganization | str,
    open_enum_validator(XAmzTargetEnableHealthServiceAccessForOrganization),
]
