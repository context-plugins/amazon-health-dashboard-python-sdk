from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountEntityAggregate(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The 12-digit Amazon Web Services account numbers that contains the affected entities."""

    count: Optional[int] = UNSET
    """The number of entities that match the filter criteria for the specified events."""

    statuses: Optional[dict[str, int]] = UNSET
    """The number of affected entities aggregated by the entity status codes."""


class AccountEntityAggregateDict(TypedDict):
    account_id: NotRequired[str]
    count: NotRequired[int]
    statuses: NotRequired[dict[str, int]]
