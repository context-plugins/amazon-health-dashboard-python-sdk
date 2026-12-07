from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Actionability(str, Enum):
    ACTION_REQUIRED = "ACTION_REQUIRED"
    ACTION_MAY_BE_REQUIRED = "ACTION_MAY_BE_REQUIRED"
    INFORMATIONAL = "INFORMATIONAL"

    __str__ = str.__str__


ActionabilityOrStr: TypeAlias = Annotated[Actionability | str, open_enum_validator(Actionability)]
