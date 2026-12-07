from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCodeOpen(str, Enum):
    """The most recent status of the event. Possible values are open, closed, and upcoming."""

    OPEN = "open"
    CLOSED = "closed"
    UPCOMING = "upcoming"

    __str__ = str.__str__


StatusCodeOpenOrStr: TypeAlias = Annotated[StatusCodeOpen | str, open_enum_validator(StatusCodeOpen)]
