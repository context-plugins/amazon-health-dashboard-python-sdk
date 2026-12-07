from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAffectedEntities(str, Enum):
    AWS_HEALTH_20160804_DESCRIBE_AFFECTED_ENTITIES = "AWSHealth_20160804.DescribeAffectedEntities"

    __str__ = str.__str__


XAmzTargetDescribeAffectedEntitiesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAffectedEntities | str, open_enum_validator(XAmzTargetDescribeAffectedEntities)
]
