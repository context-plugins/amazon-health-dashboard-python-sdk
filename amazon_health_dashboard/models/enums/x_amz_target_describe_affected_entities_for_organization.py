from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAffectedEntitiesForOrganization(str, Enum):
    AWS_HEALTH_20160804_DESCRIBE_AFFECTED_ENTITIES_FOR_ORGANIZATION = "AWSHealth_20160804.DescribeAffectedEntitiesForOrganization"

    __str__ = str.__str__


XAmzTargetDescribeAffectedEntitiesForOrganizationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAffectedEntitiesForOrganization | str,
    open_enum_validator(XAmzTargetDescribeAffectedEntitiesForOrganization),
]
