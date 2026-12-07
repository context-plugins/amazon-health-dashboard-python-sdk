from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEntityAggregates(str, Enum):
    AWS_HEALTH_20160804_DESCRIBE_ENTITY_AGGREGATES = "AWSHealth_20160804.DescribeEntityAggregates"

    __str__ = str.__str__


XAmzTargetDescribeEntityAggregatesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEntityAggregates | str, open_enum_validator(XAmzTargetDescribeEntityAggregates)
]
