from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_details import EventDetails, EventDetailsDict
from .event_details_error_item import EventDetailsErrorItem, EventDetailsErrorItemDict


class DescribeEventDetailsResponse(SdkBaseModel):
    successful_set: Optional[list[EventDetails]] = Field(default=UNSET, alias="successfulSet")
    """Information about the events that could be retrieved."""

    failed_set: Optional[list[EventDetailsErrorItem]] = Field(default=UNSET, alias="failedSet")
    """Error messages for any events that could not be retrieved."""


class DescribeEventDetailsResponseDict(TypedDict):
    successful_set: NotRequired[list[EventDetailsDict]]
    failed_set: NotRequired[list[EventDetailsErrorItemDict]]
