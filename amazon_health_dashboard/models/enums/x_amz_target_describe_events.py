from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEvents(str, Enum):
    AWS_HEALTH_20160804_DESCRIBE_EVENTS = "AWSHealth_20160804.DescribeEvents"

    __str__ = str.__str__


XAmzTargetDescribeEventsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEvents | str, open_enum_validator(XAmzTargetDescribeEvents)
]
