from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event_scope_code import EventScopeCodeOrStr


class DescribeAffectedAccountsForOrganizationResponse(SdkBaseModel):
    affected_accounts: Optional[list[str]] = Field(default=UNSET, alias="affectedAccounts")
    """A JSON set of elements of the affected accounts."""

    event_scope_code: Optional[EventScopeCodeOrStr] = Field(default=UNSET, alias="eventScopeCode")
    """This parameter specifies if the Health event is a public Amazon Web Services service event or an account-specific
    event. If the eventScopeCode value is PUBLIC, then the affectedAccounts value is always empty. If the eventScopeCode
    value is ACCOUNT_SPECIFIC, then the affectedAccounts value lists the affected Amazon Web Services accounts in your
    organization. For example, if an event affects a service such as Amazon Elastic Compute Cloud and you have Amazon
    Web Services accounts that use that service, those account IDs appear in the response. If the eventScopeCode value
    is NONE, then the eventAr"""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the results of a search are large, only a portion of the results are returned, and a nextToken pagination
    token is returned in the response. To retrieve the next batch of results, reissue the search request and include the
    returned token. When all results have been returned, the response does not contain a pagination token value."""


class DescribeAffectedAccountsForOrganizationResponseDict(TypedDict):
    affected_accounts: NotRequired[list[str]]
    event_scope_code: NotRequired[EventScopeCodeOrStr]
    next_token: NotRequired[str]
