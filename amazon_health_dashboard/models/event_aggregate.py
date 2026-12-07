from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventAggregate(SdkBaseModel):
    aggregate_value: Optional[str] = Field(default=UNSET, alias="aggregateValue")
    """The issue type for the associated count."""

    count: Optional[int] = UNSET
    """The number of events of the associated issue type."""


class EventAggregateDict(TypedDict):
    aggregate_value: NotRequired[str]
    count: NotRequired[int]
