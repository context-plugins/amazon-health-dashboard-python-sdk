from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeHealthServiceStatusForOrganizationResponse(SdkBaseModel):
    health_service_access_status_for_organization: Optional[str] = Field(
        default=UNSET, alias="healthServiceAccessStatusForOrganization"
    )
    """Information about the status of enabling or disabling the Health organizational view feature in your
    organization. Valid values are ENABLED | DISABLED | PENDING."""


class DescribeHealthServiceStatusForOrganizationResponseDict(TypedDict):
    health_service_access_status_for_organization: NotRequired[str]
