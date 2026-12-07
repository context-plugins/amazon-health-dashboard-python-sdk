from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventTypeCategoryVariantEipahs(str, Enum):
    """A list of event type category codes. Possible values are issue, accountNotification, or scheduledChange.
    Currently, the investigation value isn't supported at this time."""

    ISSUE = "issue"
    ACCOUNT_NOTIFICATION = "accountNotification"
    SCHEDULED_CHANGE = "scheduledChange"
    INVESTIGATION = "investigation"

    __str__ = str.__str__


EventTypeCategoryVariantEipahsOrStr: TypeAlias = Annotated[
    EventTypeCategoryVariantEipahs | str, open_enum_validator(EventTypeCategoryVariantEipahs)
]
