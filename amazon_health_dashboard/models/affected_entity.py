from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_code import StatusCodeOrStr


class AffectedEntity(SdkBaseModel):
    entity_arn: Optional[str] = Field(default=UNSET, alias="entityArn")
    """The unique identifier for the entity. Format: arn:aws:health:entity-region:aws-account:entity/entity-id .
    Example: arn:aws:health:us-east-1:111222333444:entity/AVh5GGT7ul1arKr1sE1K"""

    event_arn: Optional[str] = Field(default=UNSET, alias="eventArn")
    """The unique identifier for the event. The event ARN has the
    arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID format. For example, an event ARN
    might look like the following:
    arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456"""

    entity_value: Optional[str] = Field(default=UNSET, alias="entityValue")
    """The ID of the affected entity."""

    entity_url: Optional[str] = Field(default=UNSET, alias="entityUrl")
    """The URL of the affected entity."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The 12-digit Amazon Web Services account number that contains the affected entity."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedTime")
    """The most recent time that the entity was updated."""

    status_code: Optional[StatusCodeOrStr] = Field(default=UNSET, alias="statusCode")
    """The most recent status of the entity affected by the event. The possible values are IMPAIRED, UNIMPAIRED,
    UNKNOWN, PENDING, and RESOLVED."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of entity tags attached to the affected entity. Currently, the tags property isn't supported."""

    entity_metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="entityMetadata")
    """Additional metadata about the affected entity."""


class AffectedEntityDict(TypedDict):
    entity_arn: NotRequired[str]
    event_arn: NotRequired[str]
    entity_value: NotRequired[str]
    entity_url: NotRequired[str]
    aws_account_id: NotRequired[str]
    last_updated_time: NotRequired[RFC3339DateTime]
    status_code: NotRequired[StatusCodeOrStr]
    tags: NotRequired[dict[str, str]]
    entity_metadata: NotRequired[dict[str, str]]
