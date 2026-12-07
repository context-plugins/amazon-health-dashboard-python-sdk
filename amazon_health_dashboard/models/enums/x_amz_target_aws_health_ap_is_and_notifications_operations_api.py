from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsHealthApIsAndNotificationsOperationsApi(str, Enum):
    AWS_HEALTH_20160804_DESCRIBE_ENTITY_AGGREGATES_FOR_ORGANIZATION = "AWSHealth_20160804.DescribeEntityAggregatesForOrganization"

    __str__ = str.__str__


XAmzTargetAwsHealthApIsAndNotificationsOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsHealthApIsAndNotificationsOperationsApi | str,
    open_enum_validator(XAmzTargetAwsHealthApIsAndNotificationsOperationsApi),
]
