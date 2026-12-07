from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventAccountFilter(SdkBaseModel):
    event_arn: str = Field(alias="eventArn")
    """The unique identifier for the event. The event ARN has the
    arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID format. For example, an event ARN
    might look like the following:
    arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456"""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The 12-digit Amazon Web Services account numbers that contains the affected entities."""


class EventAccountFilterDict(TypedDict):
    event_arn: str
    aws_account_id: NotRequired[str]
