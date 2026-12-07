from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.actionability_variant_sfrskf import ActionabilityVariantSfrskfOrStr
from .enums.event_scope_code import EventScopeCodeOrStr
from .enums.event_type_category_variant_eipahs import EventTypeCategoryVariantEipahsOrStr
from .enums.persona import PersonaOrStr
from .enums.status_code_open import StatusCodeOpenOrStr


class OrganizationEvent(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The unique identifier for the event. The event ARN has the
    arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID format. For example, an event ARN
    might look like the following:
    arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456"""

    service: Optional[str] = UNSET
    """The Amazon Web Services service that is affected by the event, such as EC2 and RDS."""

    event_type_code: Optional[str] = Field(default=UNSET, alias="eventTypeCode")
    """The unique identifier for the event type. The format is AWS_SERVICE_DESCRIPTION. For example,
    AWS_EC2_SYSTEM_MAINTENANCE_EVENT."""

    event_type_category: Optional[EventTypeCategoryVariantEipahsOrStr] = Field(default=UNSET, alias="eventTypeCategory")
    """A list of event type category codes. Possible values are issue, accountNotification, or scheduledChange.
    Currently, the investigation value isn't supported at this time."""

    event_scope_code: Optional[EventScopeCodeOrStr] = Field(default=UNSET, alias="eventScopeCode")
    """This parameter specifies if the Health event is a public Amazon Web Services service event or an account-specific
    event. If the eventScopeCode value is PUBLIC, then the affectedAccounts value is always empty. If the eventScopeCode
    value is ACCOUNT_SPECIFIC, then the affectedAccounts value lists the affected Amazon Web Services accounts in your
    organization. For example, if an event affects a service such as Amazon Elastic Compute Cloud and you have Amazon
    Web Services accounts that use that service, those account IDs appear in the response. If the eventScopeCode value
    is NONE, then the eventAr"""

    region: Optional[str] = UNSET
    """The Amazon Web Services Region name of the event."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The date and time that the event began."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The date and time that the event ended."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedTime")
    """The most recent date and time that the event was updated."""

    status_code: Optional[StatusCodeOpenOrStr] = Field(default=UNSET, alias="statusCode")
    """The most recent status of the event. Possible values are open, closed, and upcoming."""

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


class OrganizationEventDict(TypedDict):
    arn: NotRequired[str]
    service: NotRequired[str]
    event_type_code: NotRequired[str]
    event_type_category: NotRequired[EventTypeCategoryVariantEipahsOrStr]
    event_scope_code: NotRequired[EventScopeCodeOrStr]
    region: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    last_updated_time: NotRequired[RFC3339DateTime]
    status_code: NotRequired[StatusCodeOpenOrStr]
    actionability: NotRequired[ActionabilityVariantSfrskfOrStr]
    personas: NotRequired[list[PersonaOrStr]]
