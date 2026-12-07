from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_filter import EventFilter, EventFilterDict


class DescribeEventAggregatesRequest(SdkBaseModel):
    filter: Optional[EventFilter] = UNSET
    aggregate_field: Literal["eventTypeCategory"] = Field(default="eventTypeCategory", alias="aggregateField")
    """The only currently supported value is eventTypeCategory."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return in one batch, between 10 and 100, inclusive."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the results of a search are large, only a portion of the results are returned, and a nextToken pagination
    token is returned in the response. To retrieve the next batch of results, reissue the search request and include the
    returned token. When all results have been returned, the response does not contain a pagination token value."""


class DescribeEventAggregatesRequestDict(TypedDict):
    filter: NotRequired[EventFilterDict]
    aggregate_field: Literal["eventTypeCategory"]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
