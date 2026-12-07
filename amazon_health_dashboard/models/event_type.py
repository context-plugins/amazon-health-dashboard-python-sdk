from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.actionability_variant_sfrskf import ActionabilityVariantSfrskfOrStr
from .enums.category import CategoryOrStr
from .enums.persona import PersonaOrStr


class EventType(SdkBaseModel):
    service: Optional[str] = UNSET
    """The Amazon Web Services service that is affected by the event. For example, EC2, RDS."""

    code: Optional[str] = UNSET
    """The unique identifier for the event type. The format is AWS_SERVICE_DESCRIPTION ; for example,
    AWS_EC2_SYSTEM_MAINTENANCE_EVENT."""

    category: Optional[CategoryOrStr] = UNSET
    """A list of event type category codes. Possible values are issue, accountNotification, or scheduledChange.
    Currently, the investigation value isn't supported at this time."""

    actionability: Optional[ActionabilityVariantSfrskfOrStr] = UNSET
    """The actionability classification of the event. Possible values are ACTION_REQUIRED, ACTION_MAY_BE_REQUIRED and
    INFORMATIONAL. Events with ACTION_REQUIRED actionability require customer action to resolve or mitigate the event.
    Events with ACTION_MAY_BE_REQUIRED actionability indicates that the current status is unknown or conditional and
    inspection is needed to determine if action is required. Events with INFORMATIONAL actionability are provided for
    awareness and do not require immediate action."""

    personas: Optional[list[PersonaOrStr]] = UNSET
    """A list of persona classifications that indicate the target audience for the event. Possible values are
    OPERATIONS, SECURITY, and BILLING. Events can be associated with multiple personas to indicate relevance to
    different teams or roles within an organization."""


class EventTypeDict(TypedDict):
    service: NotRequired[str]
    code: NotRequired[str]
    category: NotRequired[CategoryOrStr]
    actionability: NotRequired[ActionabilityVariantSfrskfOrStr]
    personas: NotRequired[list[PersonaOrStr]]
