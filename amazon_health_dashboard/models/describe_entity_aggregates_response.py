from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entity_aggregate import EntityAggregate, EntityAggregateDict


class DescribeEntityAggregatesResponse(SdkBaseModel):
    entity_aggregates: Optional[list[EntityAggregate]] = Field(default=UNSET, alias="entityAggregates")
    """The number of entities that are affected by each of the specified events."""


class DescribeEntityAggregatesResponseDict(TypedDict):
    entity_aggregates: NotRequired[list[EntityAggregateDict]]
