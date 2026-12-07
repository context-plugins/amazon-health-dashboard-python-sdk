from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventStatusCode(str, Enum):
    OPEN = "open"
    CLOSED = "closed"
    UPCOMING = "upcoming"

    __str__ = str.__str__


EventStatusCodeOrStr: TypeAlias = Annotated[EventStatusCode | str, open_enum_validator(EventStatusCode)]
