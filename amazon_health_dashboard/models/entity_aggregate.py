from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EntityAggregate(SdkBaseModel):
    event_arn: Optional[str] = Field(default=UNSET, alias="eventArn")
    """The unique identifier for the event. The event ARN has the
    arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID format. For example, an event ARN
    might look like the following:
    arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456"""

    count: Optional[int] = UNSET
    """The number of entities that match the criteria for the specified events."""

    statuses: Optional[dict[str, int]] = UNSET
    """The number of affected entities aggregated by the entity status codes."""


class EntityAggregateDict(TypedDict):
    event_arn: NotRequired[str]
    count: NotRequired[int]
    statuses: NotRequired[dict[str, int]]
