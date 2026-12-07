from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_time_range import DateTimeRange, DateTimeRangeDict
from .enums.actionability import ActionabilityOrStr
from .enums.event_status_code import EventStatusCodeOrStr
from .enums.event_type_category import EventTypeCategoryOrStr
from .enums.persona import PersonaOrStr


class OrganizationEventFilter(SdkBaseModel):
    actionabilities: Optional[list[ActionabilityOrStr]] = UNSET
    """A list of actionability values to filter events. Use this to filter events based on whether they require action
    (ACTION_REQUIRED), may require action (ACTION_MAY_BE_REQUIRED) or are informational (INFORMATIONAL)."""

    event_type_codes: Optional[list[str]] = Field(default=UNSET, alias="eventTypeCodes")
    """A list of unique identifiers for event types. For example,
    "AWS_EC2_SYSTEM_MAINTENANCE_EVENT","AWS_RDS_MAINTENANCE_SCHEDULED"."""

    aws_account_ids: Optional[list[str]] = Field(default=UNSET, alias="awsAccountIds")
    """A list of 12-digit Amazon Web Services account numbers that contains the affected entities."""

    services: Optional[list[str]] = UNSET
    """The Amazon Web Services services associated with the event. For example, EC2, RDS."""

    regions: Optional[list[str]] = UNSET
    """A list of Amazon Web Services Regions."""

    start_time: Optional[DateTimeRange] = Field(default=UNSET, alias="startTime")
    end_time: Optional[DateTimeRange] = Field(default=UNSET, alias="endTime")
    last_updated_time: Optional[DateTimeRange] = Field(default=UNSET, alias="lastUpdatedTime")
    entity_arns: Optional[list[str]] = Field(default=UNSET, alias="entityArns")
    """A list of entity ARNs (unique identifiers)."""

    entity_values: Optional[list[str]] = Field(default=UNSET, alias="entityValues")
    """A list of entity identifiers, such as EC2 instance IDs (i-34ab692e) or EBS volumes (vol-426ab23e)."""

    event_type_categories: Optional[list[EventTypeCategoryOrStr]] = Field(default=UNSET, alias="eventTypeCategories")
    """A list of event type category codes. Possible values are issue, accountNotification, or scheduledChange.
    Currently, the investigation value isn't supported at this time."""

    event_status_codes: Optional[list[EventStatusCodeOrStr]] = Field(default=UNSET, alias="eventStatusCodes")
    """A list of event status codes."""

    personas: Optional[list[PersonaOrStr]] = UNSET
    """A list of persona values to filter events. Use this to filter events based on their target audience: OPERATIONS,
    SECURITY, or BILLING."""


class OrganizationEventFilterDict(TypedDict):
    actionabilities: NotRequired[list[ActionabilityOrStr]]
    event_type_codes: NotRequired[list[str]]
    aws_account_ids: NotRequired[list[str]]
    services: NotRequired[list[str]]
    regions: NotRequired[list[str]]
    start_time: NotRequired[DateTimeRangeDict]
    end_time: NotRequired[DateTimeRangeDict]
    last_updated_time: NotRequired[DateTimeRangeDict]
    entity_arns: NotRequired[list[str]]
    entity_values: NotRequired[list[str]]
    event_type_categories: NotRequired[list[EventTypeCategoryOrStr]]
    event_status_codes: NotRequired[list[EventStatusCodeOrStr]]
    personas: NotRequired[list[PersonaOrStr]]
