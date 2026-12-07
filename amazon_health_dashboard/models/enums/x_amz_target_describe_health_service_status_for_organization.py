from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeHealthServiceStatusForOrganization(str, Enum):
    AWS_HEALTH_20160804_DESCRIBE_HEALTH_SERVICE_STATUS_FOR_ORGANIZATION = "AWSHealth_20160804.DescribeHealthServiceStatusForOrganization"

    __str__ = str.__str__


XAmzTargetDescribeHealthServiceStatusForOrganizationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeHealthServiceStatusForOrganization | str,
    open_enum_validator(XAmzTargetDescribeHealthServiceStatusForOrganization),
]
