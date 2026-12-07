from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OrganizationEventDetailsErrorItem(SdkBaseModel):
    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """Error information returned when a DescribeEventDetailsForOrganization operation can't find a specified event."""

    event_arn: Optional[str] = Field(default=UNSET, alias="eventArn")
    """The unique identifier for the event. The event ARN has the
    arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID format. For example, an event ARN
    might look like the following:
    arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456"""

    error_name: Optional[str] = Field(default=UNSET, alias="errorName")
    """The name of the error."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """A message that describes the error. If you call the DescribeEventDetailsForOrganization operation and receive one
    of the following errors, follow the recommendations in the message: We couldn't find a public event that matches
    your request. To find an event that is account specific, you must enter an Amazon Web Services account ID in the
    request. We couldn't find an account specific event for the specified Amazon Web Services account. To find an event
    that is public, you must enter a null value for the Amazon Web Services account ID in the request. Your Amazon Web
    Services account doesn't incl"""


class OrganizationEventDetailsErrorItemDict(TypedDict):
    aws_account_id: NotRequired[str]
    event_arn: NotRequired[str]
    error_name: NotRequired[str]
    error_message: NotRequired[str]
