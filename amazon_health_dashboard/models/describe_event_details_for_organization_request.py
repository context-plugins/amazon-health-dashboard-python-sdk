from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_account_filter import EventAccountFilter, EventAccountFilterDict


class DescribeEventDetailsForOrganizationRequest(SdkBaseModel):
    organization_event_detail_filters: list[EventAccountFilter] = Field(alias="organizationEventDetailFilters")
    """A set of JSON elements that includes the awsAccountId and the eventArn."""

    locale: Optional[str] = UNSET
    """The locale (language) to return information in. English (en) is the default and the only supported value at this
    time."""


class DescribeEventDetailsForOrganizationRequestDict(TypedDict):
    organization_event_detail_filters: list[EventAccountFilterDict]
    locale: NotRequired[str]
