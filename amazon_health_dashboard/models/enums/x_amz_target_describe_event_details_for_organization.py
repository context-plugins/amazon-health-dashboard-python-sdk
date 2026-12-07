from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEventDetailsForOrganization(str, Enum):
    AWS_HEALTH_20160804_DESCRIBE_EVENT_DETAILS_FOR_ORGANIZATION = "AWSHealth_20160804.DescribeEventDetailsForOrganization"

    __str__ = str.__str__


XAmzTargetDescribeEventDetailsForOrganizationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEventDetailsForOrganization | str,
    open_enum_validator(XAmzTargetDescribeEventDetailsForOrganization),
]
