from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DateTimeRange(SdkBaseModel):
    from_: Optional[RFC3339DateTime] = Field(default=UNSET, alias="from")
    """The starting date and time of a time range."""

    to: Optional[RFC3339DateTime] = UNSET
    """The ending date and time of a time range."""


class DateTimeRangeDict(TypedDict):
    from_: NotRequired[RFC3339DateTime]
    to: NotRequired[RFC3339DateTime]
