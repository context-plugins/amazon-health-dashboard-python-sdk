from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeEventDetailsRequest(SdkBaseModel):
    event_arns: list[str] = Field(alias="eventArns")
    """A list of event ARNs (unique identifiers). For example:
    "arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-CDE456",
    "arn:aws:health:us-west-1::event/EBS/AWS_EBS_LOST_VOLUME/AWS_EBS_LOST_VOLUME_CHI789_JKL101"
    """

    locale: Optional[str] = UNSET
    """The locale (language) to return information in. English (en) is the default and the only supported value at this
    time."""


class DescribeEventDetailsRequestDict(TypedDict):
    event_arns: list[str]
    locale: NotRequired[str]
