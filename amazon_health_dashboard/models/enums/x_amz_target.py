from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    AWS_HEALTH_20160804_DESCRIBE_AFFECTED_ACCOUNTS_FOR_ORGANIZATION = "AWSHealth_20160804.DescribeAffectedAccountsForOrganization"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
