from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_entity_aggregate import OrganizationEntityAggregate, OrganizationEntityAggregateDict


class DescribeEntityAggregatesForOrganizationResponse(SdkBaseModel):
    organization_entity_aggregates: Optional[list[OrganizationEntityAggregate]] = Field(
        default=UNSET, alias="organizationEntityAggregates"
    )
    """The list of entity aggregates for each of the specified accounts that are affected by each of the specified
    events."""


class DescribeEntityAggregatesForOrganizationResponseDict(TypedDict):
    organization_entity_aggregates: NotRequired[list[OrganizationEntityAggregateDict]]
