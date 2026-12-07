from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_time_range import DateTimeRange, DateTimeRangeDict
from .enums.actionability import ActionabilityOrStr
from .enums.event_status_code import EventStatusCodeOrStr
from .enums.event_type_category import EventTypeCategoryOrStr
from .enums.persona import PersonaOrStr


class EventFilter(SdkBaseModel):
    actionabilities: Optional[list[ActionabilityOrStr]] = UNSET
    """A list of actionability values to filter events. Use this to filter events based on whether they require action
    (ACTION_REQUIRED), may require action (ACTION_MAY_BE_REQUIRED) or are informational (INFORMATIONAL)."""

    event_arns: Optional[list[str]] = Field(default=UNSET, alias="eventArns")
    """A list of event ARNs (unique identifiers). For example:
    "arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-CDE456",
    "arn:aws:health:us-west-1::event/EBS/AWS_EBS_LOST_VOLUME/AWS_EBS_LOST_VOLUME_CHI789_JKL101"
    """

    event_type_codes: Optional[list[str]] = Field(default=UNSET, alias="eventTypeCodes")
    """A list of unique identifiers for event types. For example,
    "AWS_EC2_SYSTEM_MAINTENANCE_EVENT","AWS_RDS_MAINTENANCE_SCHEDULED"."""

    services: Optional[list[str]] = UNSET
    """The Amazon Web Services services associated with the event. For example, EC2, RDS."""

    regions: Optional[list[str]] = UNSET
    """A list of Amazon Web Services Regions."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="availabilityZones")
    """A list of Amazon Web Services Availability Zones."""

    start_times: Optional[list[DateTimeRange]] = Field(default=UNSET, alias="startTimes")
    """A list of dates and times that the event began."""

    end_times: Optional[list[DateTimeRange]] = Field(default=UNSET, alias="endTimes")
    """A list of dates and times that the event ended."""

    last_updated_times: Optional[list[DateTimeRange]] = Field(default=UNSET, alias="lastUpdatedTimes")
    """A list of dates and times that the event was last updated."""

    entity_arns: Optional[list[str]] = Field(default=UNSET, alias="entityArns")
    """A list of entity ARNs (unique identifiers)."""

    entity_values: Optional[list[str]] = Field(default=UNSET, alias="entityValues")
    """A list of entity identifiers, such as EC2 instance IDs (i-34ab692e) or EBS volumes (vol-426ab23e)."""

    event_type_categories: Optional[list[EventTypeCategoryOrStr]] = Field(default=UNSET, alias="eventTypeCategories")
    """A list of event type category codes. Possible values are issue, accountNotification, or scheduledChange.
    Currently, the investigation value isn't supported at this time."""

    tags: Optional[list[str]] = UNSET
    """A map of entity tags attached to the affected entity. Currently, the tags property isn't supported."""

    event_status_codes: Optional[list[EventStatusCodeOrStr]] = Field(default=UNSET, alias="eventStatusCodes")
    """A list of event status codes."""

    personas: Optional[list[PersonaOrStr]] = UNSET
    """A list of persona values to filter events. Use this to filter events based on their target audience: OPERATIONS,
    SECURITY, or BILLING."""


class EventFilterDict(TypedDict):
    actionabilities: NotRequired[list[ActionabilityOrStr]]
    event_arns: NotRequired[list[str]]
    event_type_codes: NotRequired[list[str]]
    services: NotRequired[list[str]]
    regions: NotRequired[list[str]]
    availability_zones: NotRequired[list[str]]
    start_times: NotRequired[list[DateTimeRangeDict]]
    end_times: NotRequired[list[DateTimeRangeDict]]
    last_updated_times: NotRequired[list[DateTimeRangeDict]]
    entity_arns: NotRequired[list[str]]
    entity_values: NotRequired[list[str]]
    event_type_categories: NotRequired[list[EventTypeCategoryOrStr]]
    tags: NotRequired[list[str]]
    event_status_codes: NotRequired[list[EventStatusCodeOrStr]]
    personas: NotRequired[list[PersonaOrStr]]
