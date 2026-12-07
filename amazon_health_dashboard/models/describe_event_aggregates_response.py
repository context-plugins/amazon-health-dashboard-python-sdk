from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_aggregate import EventAggregate, EventAggregateDict


class DescribeEventAggregatesResponse(SdkBaseModel):
    event_aggregates: Optional[list[EventAggregate]] = Field(default=UNSET, alias="eventAggregates")
    """The number of events in each category that meet the optional filter criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the results of a search are large, only a portion of the results are returned, and a nextToken pagination
    token is returned in the response. To retrieve the next batch of results, reissue the search request and include the
    returned token. When all results have been returned, the response does not contain a pagination token value."""


class DescribeEventAggregatesResponseDict(TypedDict):
    event_aggregates: NotRequired[list[EventAggregateDict]]
    next_token: NotRequired[str]
