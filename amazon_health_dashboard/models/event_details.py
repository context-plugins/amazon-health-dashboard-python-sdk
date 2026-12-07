from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event import Event, EventDict
from .event_description import EventDescription, EventDescriptionDict


class EventDetails(SdkBaseModel):
    event: Optional[Event] = UNSET
    event_description: Optional[EventDescription] = Field(default=UNSET, alias="eventDescription")
    event_metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="eventMetadata")
    """Additional metadata about the event."""


class EventDetailsDict(TypedDict):
    event: NotRequired[EventDict]
    event_description: NotRequired[EventDescriptionDict]
    event_metadata: NotRequired[dict[str, str]]
