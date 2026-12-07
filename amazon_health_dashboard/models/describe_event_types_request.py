from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_type_filter import EventTypeFilter, EventTypeFilterDict


class DescribeEventTypesRequest(SdkBaseModel):
    filter: Optional[EventTypeFilter] = UNSET
    locale: Optional[str] = UNSET
    """The locale (language) to return information in. English (en) is the default and the only supported value at this
    time."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the results of a search are large, only a portion of the results are returned, and a nextToken pagination
    token is returned in the response. To retrieve the next batch of results, reissue the search request and include the
    returned token. When all results have been returned, the response does not contain a pagination token value."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return in one batch, between 10 and 100, inclusive. If you don't specify the
    maxResults parameter, this operation returns a maximum of 30 items by default."""


class DescribeEventTypesRequestDict(TypedDict):
    filter: NotRequired[EventTypeFilterDict]
    locale: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
