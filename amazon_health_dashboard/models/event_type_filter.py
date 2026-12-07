from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.actionability import ActionabilityOrStr
from .enums.event_type_category import EventTypeCategoryOrStr
from .enums.persona import PersonaOrStr


class EventTypeFilter(SdkBaseModel):
    event_type_codes: Optional[list[str]] = Field(default=UNSET, alias="eventTypeCodes")
    """A list of event type codes."""

    services: Optional[list[str]] = UNSET
    """The Amazon Web Services services associated with the event. For example, EC2, RDS."""

    event_type_categories: Optional[list[EventTypeCategoryOrStr]] = Field(default=UNSET, alias="eventTypeCategories")
    """A list of event type category codes. Possible values are issue, accountNotification, or scheduledChange.
    Currently, the investigation value isn't supported at this time."""

    actionabilities: Optional[list[ActionabilityOrStr]] = UNSET
    """A list of actionability values to filter event types. Possible values are ACTION_REQUIRED, ACTION_MAY_BE_REQUIRED
    and INFORMATIONAL."""

    personas: Optional[list[PersonaOrStr]] = UNSET
    """A list of persona classifications to filter event types. Possible values are OPERATIONS, SECURITY, and
    BILLING."""


class EventTypeFilterDict(TypedDict):
    event_type_codes: NotRequired[list[str]]
    services: NotRequired[list[str]]
    event_type_categories: NotRequired[list[EventTypeCategoryOrStr]]
    actionabilities: NotRequired[list[ActionabilityOrStr]]
    personas: NotRequired[list[PersonaOrStr]]
