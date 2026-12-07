from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_entity_aggregate import AccountEntityAggregate, AccountEntityAggregateDict


class OrganizationEntityAggregate(SdkBaseModel):
    event_arn: Optional[str] = Field(default=UNSET, alias="eventArn")
    """A list of event ARNs (unique identifiers). For example:
    "arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-CDE456",
    "arn:aws:health:us-west-1::event/EBS/AWS_EBS_LOST_VOLUME/AWS_EBS_LOST_VOLUME_CHI789_JKL101"
    """

    count: Optional[int] = UNSET
    """The number of entities for the organization that match the filter criteria for the specified events."""

    statuses: Optional[dict[str, int]] = UNSET
    """The number of affected entities aggregated by the entitiy status codes."""

    accounts: Optional[list[AccountEntityAggregate]] = UNSET
    """A list of entity aggregates for each of the specified accounts in your organization that are affected by a
    specific event. If there are no awsAccountIds provided in the request, this field will be empty in the response."""


class OrganizationEntityAggregateDict(TypedDict):
    event_arn: NotRequired[str]
    count: NotRequired[int]
    statuses: NotRequired[dict[str, int]]
    accounts: NotRequired[list[AccountEntityAggregateDict]]
