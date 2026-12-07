from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class LifecycleEvent(SdkBaseModel):
    lifecycle_event_type: Optional[str] = Field(default=UNSET, alias="lifecycleEventType")
    """The type of lifecycle event (for example, end-of-support, end-of-life)."""

    date: Optional[RFC3339DateTime] = UNSET
    """The date of the lifecycle event."""

    regions: Optional[list[str]] = UNSET
    """The Amazon Web Services Regions affected by this lifecycle event."""

    impact_risks: Optional[list[str]] = Field(default=UNSET, alias="impactRisks")
    """The potential impact risks associated with this lifecycle event."""

    description: Optional[str] = UNSET
    """A description of the lifecycle event."""


class LifecycleEventDict(TypedDict):
    lifecycle_event_type: NotRequired[str]
    date: NotRequired[RFC3339DateTime]
    regions: NotRequired[list[str]]
    impact_risks: NotRequired[list[str]]
    description: NotRequired[str]
