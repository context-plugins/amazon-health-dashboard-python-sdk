from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEventDetails(str, Enum):
    AWS_HEALTH_20160804_DESCRIBE_EVENT_DETAILS = "AWSHealth_20160804.DescribeEventDetails"

    __str__ = str.__str__


XAmzTargetDescribeEventDetailsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEventDetails | str, open_enum_validator(XAmzTargetDescribeEventDetails)
]
