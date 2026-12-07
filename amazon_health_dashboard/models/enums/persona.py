from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Persona(str, Enum):
    OPERATIONS = "OPERATIONS"
    SECURITY = "SECURITY"
    BILLING = "BILLING"

    __str__ = str.__str__


PersonaOrStr: TypeAlias = Annotated[Persona | str, open_enum_validator(Persona)]
