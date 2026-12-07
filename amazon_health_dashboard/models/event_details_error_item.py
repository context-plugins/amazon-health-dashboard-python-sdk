from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventDetailsErrorItem(SdkBaseModel):
    event_arn: Optional[str] = Field(default=UNSET, alias="eventArn")
    """The unique identifier for the event. The event ARN has the
    arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID format. For example, an event ARN
    might look like the following:
    arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456"""

    error_name: Optional[str] = Field(default=UNSET, alias="errorName")
    """The name of the error."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """A message that describes the error."""


class EventDetailsErrorItemDict(TypedDict):
    event_arn: NotRequired[str]
    error_name: NotRequired[str]
    error_message: NotRequired[str]
