from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCode(str, Enum):
    """The most recent status of the entity affected by the event. The possible values are IMPAIRED, UNIMPAIRED,
    UNKNOWN, PENDING, and RESOLVED."""

    IMPAIRED = "IMPAIRED"
    UNIMPAIRED = "UNIMPAIRED"
    UNKNOWN = "UNKNOWN"
    PENDING = "PENDING"
    RESOLVED = "RESOLVED"

    __str__ = str.__str__


StatusCodeOrStr: TypeAlias = Annotated[StatusCode | str, open_enum_validator(StatusCode)]
