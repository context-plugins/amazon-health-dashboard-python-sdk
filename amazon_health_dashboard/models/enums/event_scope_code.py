from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventScopeCode(str, Enum):
    """This parameter specifies if the Health event is a public Amazon Web Services service event or an account-specific
    event. If the eventScopeCode value is PUBLIC, then the affectedAccounts value is always empty. If the eventScopeCode
    value is ACCOUNT_SPECIFIC, then the affectedAccounts value lists the affected Amazon Web Services accounts in your
    organization. For example, if an event affects a service such as Amazon Elastic Compute Cloud and you have Amazon
    Web Services accounts that use that service, those account IDs appear in the response. If the eventScopeCode value
    is NONE, then the eventAr"""

    PUBLIC = "PUBLIC"
    ACCOUNT_SPECIFIC = "ACCOUNT_SPECIFIC"
    NONE = "NONE"

    __str__ = str.__str__


EventScopeCodeOrStr: TypeAlias = Annotated[EventScopeCode | str, open_enum_validator(EventScopeCode)]
