from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_time_range import DateTimeRange, DateTimeRangeDict
from .enums.status_code_variant_jdpaso import StatusCodeVariantJdpasoOrStr


class EntityFilter(SdkBaseModel):
    event_arns: list[str] = Field(alias="eventArns")
    """A list of event ARNs (unique identifiers). For example:
    "arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-CDE456",
    "arn:aws:health:us-west-1::event/EBS/AWS_EBS_LOST_VOLUME/AWS_EBS_LOST_VOLUME_CHI789_JKL101"
    """

    entity_arns: Optional[list[str]] = Field(default=UNSET, alias="entityArns")
    """A list of entity ARNs (unique identifiers)."""

    entity_values: Optional[list[str]] = Field(default=UNSET, alias="entityValues")
    """A list of IDs for affected entities."""

    last_updated_times: Optional[list[DateTimeRange]] = Field(default=UNSET, alias="lastUpdatedTimes")
    """A list of the most recent dates and times that the entity was updated."""

    tags: Optional[list[str]] = UNSET
    """A map of entity tags attached to the affected entity. Currently, the tags property isn't supported."""

    status_codes: Optional[list[StatusCodeVariantJdpasoOrStr]] = Field(default=UNSET, alias="statusCodes")
    """A list of entity status codes (IMPAIRED, UNIMPAIRED, or UNKNOWN)."""


class EntityFilterDict(TypedDict):
    event_arns: list[str]
    entity_arns: NotRequired[list[str]]
    entity_values: NotRequired[list[str]]
    last_updated_times: NotRequired[list[DateTimeRangeDict]]
    tags: NotRequired[list[str]]
    status_codes: NotRequired[list[StatusCodeVariantJdpasoOrStr]]
