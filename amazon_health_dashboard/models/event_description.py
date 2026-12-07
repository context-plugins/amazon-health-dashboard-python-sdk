from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventDescription(SdkBaseModel):
    latest_description: Optional[str] = Field(default=UNSET, alias="latestDescription")
    """The most recent description of the event."""


class EventDescriptionDict(TypedDict):
    latest_description: NotRequired[str]
