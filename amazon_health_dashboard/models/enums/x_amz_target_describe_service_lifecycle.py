from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeServiceLifecycle(str, Enum):
    AWS_HEALTH_20160804_DESCRIBE_SERVICE_LIFECYCLE = "AWSHealth_20160804.DescribeServiceLifecycle"

    __str__ = str.__str__


XAmzTargetDescribeServiceLifecycleOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeServiceLifecycle | str, open_enum_validator(XAmzTargetDescribeServiceLifecycle)
]
