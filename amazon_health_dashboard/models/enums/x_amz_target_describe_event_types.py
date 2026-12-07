from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEventTypes(str, Enum):
    AWS_HEALTH_20160804_DESCRIBE_EVENT_TYPES = "AWSHealth_20160804.DescribeEventTypes"

    __str__ = str.__str__


XAmzTargetDescribeEventTypesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEventTypes | str, open_enum_validator(XAmzTargetDescribeEventTypes)
]
