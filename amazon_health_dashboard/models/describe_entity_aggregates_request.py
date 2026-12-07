from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeEntityAggregatesRequest(SdkBaseModel):
    event_arns: Optional[list[str]] = Field(default=UNSET, alias="eventArns")
    """A list of event ARNs (unique identifiers). For example:
    "arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-CDE456",
    "arn:aws:health:us-west-1::event/EBS/AWS_EBS_LOST_VOLUME/AWS_EBS_LOST_VOLUME_CHI789_JKL101"
    """


class DescribeEntityAggregatesRequestDict(TypedDict):
    event_arns: NotRequired[list[str]]
