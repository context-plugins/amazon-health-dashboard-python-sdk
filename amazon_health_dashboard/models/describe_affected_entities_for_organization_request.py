from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entity_account_filter import EntityAccountFilter, EntityAccountFilterDict
from .event_account_filter import EventAccountFilter, EventAccountFilterDict


class DescribeAffectedEntitiesForOrganizationRequest(SdkBaseModel):
    organization_entity_filters: Optional[list[EventAccountFilter]] = Field(
        default=UNSET, alias="organizationEntityFilters"
    )
    """A JSON set of elements including the awsAccountId and the eventArn."""

    locale: Optional[str] = UNSET
    """The locale (language) to return information in. English (en) is the default and the only supported value at this
    time."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the results of a search are large, only a portion of the results are returned, and a nextToken pagination
    token is returned in the response. To retrieve the next batch of results, reissue the search request and include the
    returned token. When all results have been returned, the response does not contain a pagination token value."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return in one batch, between 1 and 100, inclusive."""

    organization_entity_account_filters: Optional[list[EntityAccountFilter]] = Field(
        default=UNSET, alias="organizationEntityAccountFilters"
    )
    """A JSON set of elements including the awsAccountId, eventArn and a set of statusCodes."""


class DescribeAffectedEntitiesForOrganizationRequestDict(TypedDict):
    organization_entity_filters: NotRequired[list[EventAccountFilterDict]]
    locale: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    organization_entity_account_filters: NotRequired[list[EntityAccountFilterDict]]
