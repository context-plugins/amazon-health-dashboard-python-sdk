from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventTypeCategory(str, Enum):
    ISSUE = "issue"
    ACCOUNT_NOTIFICATION = "accountNotification"
    SCHEDULED_CHANGE = "scheduledChange"
    INVESTIGATION = "investigation"

    __str__ = str.__str__


EventTypeCategoryOrStr: TypeAlias = Annotated[EventTypeCategory | str, open_enum_validator(EventTypeCategory)]
