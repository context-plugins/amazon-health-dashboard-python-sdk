from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_event_details import OrganizationEventDetails, OrganizationEventDetailsDict
from .organization_event_details_error_item import (
    OrganizationEventDetailsErrorItem,
    OrganizationEventDetailsErrorItemDict,
)


class DescribeEventDetailsForOrganizationResponse(SdkBaseModel):
    successful_set: Optional[list[OrganizationEventDetails]] = Field(default=UNSET, alias="successfulSet")
    """Information about the events that could be retrieved."""

    failed_set: Optional[list[OrganizationEventDetailsErrorItem]] = Field(default=UNSET, alias="failedSet")
    """Error messages for any events that could not be retrieved."""


class DescribeEventDetailsForOrganizationResponseDict(TypedDict):
    successful_set: NotRequired[list[OrganizationEventDetailsDict]]
    failed_set: NotRequired[list[OrganizationEventDetailsErrorItemDict]]
