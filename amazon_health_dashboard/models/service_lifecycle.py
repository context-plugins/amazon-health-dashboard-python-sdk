from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_event import LifecycleEvent, LifecycleEventDict


class ServiceLifecycle(SdkBaseModel):
    service: Optional[str] = UNSET
    """The name of the Amazon Web Services service."""

    version: Optional[str] = UNSET
    """The version of the service."""

    title: Optional[str] = UNSET
    """A human-readable title for the lifecycle entry."""

    recommended_version: Optional[str] = Field(default=UNSET, alias="recommendedVersion")
    """The recommended version to upgrade to."""

    lifecycle_events: Optional[list[LifecycleEvent]] = Field(default=UNSET, alias="lifecycleEvents")
    """The list of lifecycle events for this service version."""


class ServiceLifecycleDict(TypedDict):
    service: NotRequired[str]
    version: NotRequired[str]
    title: NotRequired[str]
    recommended_version: NotRequired[str]
    lifecycle_events: NotRequired[list[LifecycleEventDict]]
