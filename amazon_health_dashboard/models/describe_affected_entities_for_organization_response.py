from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .affected_entity import AffectedEntity, AffectedEntityDict
from .organization_affected_entities_error_item import (
    OrganizationAffectedEntitiesErrorItem,
    OrganizationAffectedEntitiesErrorItemDict,
)


class DescribeAffectedEntitiesForOrganizationResponse(SdkBaseModel):
    entities: Optional[list[AffectedEntity]] = UNSET
    """A JSON set of elements including the awsAccountId and its entityArn, entityValue and its entityArn,
    lastUpdatedTime, and statusCode."""

    failed_set: Optional[list[OrganizationAffectedEntitiesErrorItem]] = Field(default=UNSET, alias="failedSet")
    """A JSON set of elements of the failed response, including the awsAccountId, errorMessage, errorName, and
    eventArn."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the results of a search are large, only a portion of the results are returned, and a nextToken pagination
    token is returned in the response. To retrieve the next batch of results, reissue the search request and include the
    returned token. When all results have been returned, the response does not contain a pagination token value."""


class DescribeAffectedEntitiesForOrganizationResponseDict(TypedDict):
    entities: NotRequired[list[AffectedEntityDict]]
    failed_set: NotRequired[list[OrganizationAffectedEntitiesErrorItemDict]]
    next_token: NotRequired[str]
