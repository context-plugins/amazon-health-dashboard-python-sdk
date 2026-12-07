from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_type import EventType, EventTypeDict


class DescribeEventTypesResponse(SdkBaseModel):
    event_types: Optional[list[EventType]] = Field(default=UNSET, alias="eventTypes")
    """A list of event types that match the filter criteria. Event types have a category (issue, accountNotification, or
    scheduledChange), a service (for example, EC2, RDS, DATAPIPELINE, BILLING), and a code (in the format
    AWS_SERVICE_DESCRIPTION ; for example, AWS_EC2_SYSTEM_MAINTENANCE_EVENT)."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the results of a search are large, only a portion of the results are returned, and a nextToken pagination
    token is returned in the response. To retrieve the next batch of results, reissue the search request and include the
    returned token. When all results have been returned, the response does not contain a pagination token value."""


class DescribeEventTypesResponseDict(TypedDict):
    event_types: NotRequired[list[EventTypeDict]]
    next_token: NotRequired[str]
