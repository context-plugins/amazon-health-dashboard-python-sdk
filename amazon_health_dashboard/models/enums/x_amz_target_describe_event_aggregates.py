from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEventAggregates(str, Enum):
    AWS_HEALTH_20160804_DESCRIBE_EVENT_AGGREGATES = "AWSHealth_20160804.DescribeEventAggregates"

    __str__ = str.__str__


XAmzTargetDescribeEventAggregatesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEventAggregates | str, open_enum_validator(XAmzTargetDescribeEventAggregates)
]
