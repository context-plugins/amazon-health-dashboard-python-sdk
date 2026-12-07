from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEventsForOrganization(str, Enum):
    AWS_HEALTH_20160804_DESCRIBE_EVENTS_FOR_ORGANIZATION = "AWSHealth_20160804.DescribeEventsForOrganization"

    __str__ = str.__str__


XAmzTargetDescribeEventsForOrganizationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEventsForOrganization | str, open_enum_validator(XAmzTargetDescribeEventsForOrganization)
]
