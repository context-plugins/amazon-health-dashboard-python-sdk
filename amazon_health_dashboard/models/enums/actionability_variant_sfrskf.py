from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionabilityVariantSfrskf(str, Enum):
    """The actionability classification of the event. Possible values are ACTION_REQUIRED, ACTION_MAY_BE_REQUIRED and
    INFORMATIONAL. Events with ACTION_REQUIRED actionability require customer action to resolve or mitigate the event.
    Events with ACTION_MAY_BE_REQUIRED actionability indicates that the current status is unknown or conditional and
    inspection is needed to determine if action is required. Events with INFORMATIONAL actionability are provided for
    awareness and do not require immediate action."""

    ACTION_REQUIRED = "ACTION_REQUIRED"
    ACTION_MAY_BE_REQUIRED = "ACTION_MAY_BE_REQUIRED"
    INFORMATIONAL = "INFORMATIONAL"

    __str__ = str.__str__


ActionabilityVariantSfrskfOrStr: TypeAlias = Annotated[
    ActionabilityVariantSfrskf | str, open_enum_validator(ActionabilityVariantSfrskf)
]
